"""Load a Naukri search page in Chrome and capture the JSON the page's own
/jobapi/v3/search call returns (page 1 only). No requests, no HTML parsing."""
import json
import re
import sys
import time
from pathlib import Path
from urllib.parse import quote

from selenium import webdriver

TITLES = ["data analyst", "data engineer", "bi developer", "mis"]
LOCATIONS = ["noida", "gurugram", "delhi", "new delhi", "delhi / ncr"]
EXPERIENCE = 1

API_PATH = "/jobapi/v3/search"


def slugify(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")


def build_search_url(titles, locations, experience) -> str:
    k = ", ".join(titles)
    l = ", ".join(locations)
    slug = f"{slugify(k)}-jobs-in-{slugify(locations[0])}"
    return (
        f"https://www.naukri.com/{slug}"
        f"?k={quote(k, safe='')}&l={quote(l, safe='/')}"
        f"&experience={experience}&nignbevent_src=jobsearchDeskGNB"
    )


def setup_driver(profile_path=None, profile_dir="Default", headless_mode=False):
    profile_path = profile_path or str(Path.home() / ".selenium-profile")

    options = webdriver.ChromeOptions()
    options.add_argument(f"--user-data-dir={profile_path}")
    options.add_argument(f"--profile-directory={profile_dir}")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_experimental_option("excludeSwitches", ["enable-automation"])
    # record network events so we can read the page's own API response
    options.set_capability("goog:loggingPrefs", {"performance": "ALL"})

    if headless_mode:
        options.add_argument("--headless=new")
        options.add_argument("--window-size=1920,1080")

    return webdriver.Chrome(options=options)


def capture_search_response(driver, url: str, timeout: int = 40) -> dict:
    driver.get_log("performance")  # drain old entries
    driver.get(url)

    request_id = None
    status = None
    finished = set()
    deadline = time.time() + timeout

    while time.time() < deadline:
        for entry in driver.get_log("performance"):
            msg = json.loads(entry["message"])["message"]
            method, params = msg["method"], msg["params"]

            if method == "Network.responseReceived":
                resp = params["response"]
                if API_PATH in resp["url"]:
                    request_id = params["requestId"]
                    status = resp["status"]
            elif method == "Network.loadingFinished":
                finished.add(params["requestId"])

        if request_id and request_id in finished:
            break
        time.sleep(0.5)
    else:
        raise TimeoutError("search API response not captured in time")

    print("api status seen by browser:", status)
    body = driver.execute_cdp_cmd("Network.getResponseBody", {"requestId": request_id})
    return json.loads(body["body"])


def main(url: str) -> None:
    if not url:
        url = build_search_url(TITLES, LOCATIONS, EXPERIENCE)
    print("page url:", url)


    driver = setup_driver()
    try:
        data = capture_search_response(driver, url)
    except Exception as e:
        print("failed:", e)
        sys.exit(1)
    finally:
        # driver.quit()
        pass

    print("top-level keys:", list(data.keys()))
    with open("naukri_page1.json", "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    print("saved raw response to naukri_page1.json")


if __name__ == "__main__":
    main(url=None)