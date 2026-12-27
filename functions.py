
import re
from urllib.parse import quote


def job_search_url(job_details_dict=None):

    if not job_details_dict:
        job_details_dict = {
            "Titles": "Data Analyst,Data Engineer,BI Developer,MIS",
            "MyExperience": "4",
            "LocationsPreffered": "Noida,Gurugram,Delhi,New Delhi,Delhi / NCR"
        }

    role_ = job_details_dict["Titles"].split(",")
    location_ = job_details_dict["LocationsPreffered"].split(",")

    experience = int(job_details_dict["MyExperience"])

    base_url = "https://www.naukri.com/"

    # URL-friendly job titles
    role_slugs = [
        re.sub(r"\s+", " ", r.lower()).strip().replace(" ", "-")
        for r in role_
    ]

    role_string = "-".join(role_slugs) + "-jobs"

    # URL-friendly first location
    first_location = re.sub(
        r"\s+", " ", location_[0].lower()
    ).strip().replace(" ", "-")

    location_string = "-in-" + first_location

    randldash = role_string + location_string + "?k="

    # Query parameters
    role_string = "%2C%20".join(
        quote(r.strip(), safe="") for r in role_
    )

    location_string = "&l=" + "%2C%20".join(
        quote(l.strip(), safe="") for l in location_
    )

    poststring = (
        role_string
        + location_string
        + f"&experience={experience}"
        + "&nignbevent_src=jobsearchDeskGNB"
    )

    jobsearchurl = f"{base_url}{randldash}{poststring}"

    return jobsearchurl
