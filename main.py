
import json
from pathlib import Path

from fastapi import FastAPI, Request, Form
from fastapi.templating import Jinja2Templates

from functions import job_search_url
from scrap import main
app = FastAPI()

templates = Jinja2Templates(directory="templates")


def load_job_details():
    data_path = Path(__file__).resolve().parent / "naukri_page1.json"
    with data_path.open(encoding="utf-8") as data_file:
        data = json.load(data_file)

    jobs = data.get("jobdetails", data.get("jobDetails"))
    if not isinstance(jobs, list):
        raise ValueError("naukri_page1.json must contain a jobDetails list")

    return jobs, data.get("noOfJobs", len(jobs))


@app.get("/", include_in_schema=False)
async def home(request: Request):
    jobs, total_jobs = load_job_details()

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "job_url": None,
            "jobs": jobs,
            "total_jobs": total_jobs,
        }
    )


@app.post("/generate-url")
async def generate_url(
    request: Request,
    titles: str = Form(...),
    locations: str = Form(...),
    experience: int = Form(...)
):

    job_details = {
        "Titles": titles,
        "LocationsPreffered": locations,
        "MyExperience": str(experience)
    }
    print("printing Request MetaData -------------------------------------------------------")
    print(request.method)
    print(request.url)
    print(request.headers)

    generated_url = job_search_url(job_details)
    main(url=generated_url)
    jobs, total_jobs = load_job_details()
    
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "job_url": generated_url,
            "titles": titles,
            "locations": locations,
            "experience": experience,
            "jobs": jobs,
            "total_jobs": total_jobs,
        }
        )


