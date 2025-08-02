from fastapi import FastAPI, Query
from typing import List
import uvicorn

app = FastAPI()

@app.get("/jobs/")
def get_jobs(role: str, location: str = None, skills: List[str] = Query(None)):
    # Placeholder for scraping logic
    jobs = [{"title": "ML Engineer", "company": "Acme", "location": "Remote"}]
    print(f"Received: role={role}, location={location}, skills={skills}")
    return jobs

if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)
