from fastapi import FastAPI, Request


app = FastAPI()
from functions import job_search_url
@app.get("/")
def home():
    return {"message": "Welcome to the Job Search API!"}


@app.post("/generate-url")
def generate_url(request: Request
                 , titles: str = "Data Analyst,Data Engineer,BI Developer,MIS" 
                 , locations:str = "Noida,Gurugram,Delhi,New Delhi,Delhi / NCR"
                 , experience: int = 4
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
    print("end of Request MetaData -------------------------------------------------------")


    return {"job_url": generated_url}

# {
#   "host": "127.0.0.1:8000",
#   "connection": "keep-alive",
#   "content-length": "0",
#   "sec-ch-ua-platform": "\"Windows\"",
#   "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/158.0.0.0 Safari/537.36 Edg/158.0.0.0",
#   "accept": "*/*",
#   "sec-ch-ua": "\"Chromium\";v=\"158\", \"Not.A/Brand\";v=\"24\", \"Microsoft Edge\";v=\"158\"",
#   "sec-ch-ua-mobile": "?0",
#   "origin": "http://127.0.0.1:8000",
#   "sec-fetch-site": "same-origin",
#   "sec-fetch-mode": "cors",
#   "sec-fetch-dest": "empty",
#   "referer": "http://127.0.0.1:8000/docs",
#   "accept-encoding": "gzip, deflate, br, zstd",
#   "accept-language": "en-US,en;q=0.9,en-IN;q=0.8"
# }

