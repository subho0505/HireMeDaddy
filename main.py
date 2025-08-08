from fastapi import FastAPI, Query,Body
from typing import List
import uvicorn
from bin.getproject import ProjectMatcher

app = FastAPI()


@app.post("/getProjects")
def process_job(job_description: str = Body(..., embed=True), username: str = Body(..., embed=True)):
    matcher = ProjectMatcher(job_description, username)
    top_projects = matcher.get_top_projects()
    return {"top_projects": top_projects}



if __name__ == "__main__":
    uvicorn.run(app, host="127.0.0.1", port=8000)

