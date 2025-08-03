import requests
import json
import os
import re
from dotenv import load_dotenv
from pathlib import Path

class ProjectMatcher:
    def __init__(self, job_description: str, github_username: str):
        env_path = Path(__file__).resolve().parent.parent / ".env"
        print(f"🔍 Loading environment variables from: {env_path}")
        load_dotenv(dotenv_path=env_path)

        self.GROQ_API_KEY = os.getenv("GROQ_API_KEY")
        if not self.GROQ_API_KEY:
            raise RuntimeError(f"GROQ_API_KEY not found. Check your .env file.{env_path}")

        self.job_description = job_description
        self.github_username = github_username

    def get_github_repos(self):
        url = f"https://api.github.com/users/{self.github_username}/repos"
        response = requests.get(url)
        repos = response.json()
        repo_data = []
        for repo in repos:
            repo_data.append({
                "name": repo["name"],
                "description": repo["description"] or ""
            })
        return repo_data

    def get_top_projects(self):
        repos = self.get_github_repos()
        repo_text = "\n".join([f"- {r['name']}: {r['description']}" for r in repos])

        prompt = f"""
                    You are an AI that selects the most ATS-optimized GitHub projects for a resume.

                    Job Description:
                    {self.job_description}

                    GitHub Projects:
                    {repo_text}

                    Task:
                    1. Select ONLY 2 projects that best match the job description.
                    2. For each project, rewrite its description to be concise but include as many relevant technical terms and keywords as possible from the job description (e.g. AI, Gen-AI, LLMs, OpenAI, GPT, Azure OpenAI, local models, Generative AI, frameworks, APIs, transformers).
                    3. Return ONLY a valid JSON array of objects like:
                    [
                    {{"name": "ProjectName1", "description": "Optimized ATS-friendly description"}},
                    {{"name": "ProjectName2", "description": "Optimized ATS-friendly description"}}
                    ]
                    4. Keep descriptions under 60 words but rich in keywords.
                    5. Do not add explanations or code blocks.
                    6. Ensure the JSON is valid and parsable.
                    7. Do not include any other text or comments.
                    8. MAKE IT SOUND TECHNICAL AND PROFESSIONAL.
                """

        url = "https://api.groq.com/openai/v1/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.GROQ_API_KEY}",
            "Content-Type": "application/json"
        }
        payload = {
            "model": "meta-llama/llama-4-scout-17b-16e-instruct",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.3,
            "max_tokens": 800
        }

        response = requests.post(url, headers=headers, json=payload)
        if response.status_code != 200:
            raise Exception(f"Error: {response.status_code} - {response.text}")

        content = response.json()["choices"][0]["message"]["content"].strip()

        match = re.search(r"\[.*\]", content, re.DOTALL)
        if match:
            try:
                return json.loads(match.group(0))
            except json.JSONDecodeError:
                return {"error": "Invalid JSON", "raw": content}

        return {"error": "No JSON found", "raw": content}
