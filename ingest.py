"""Fetch job postings from Greenhouse job boards and save the raw JSON to S3."""
from datetime import date

import requests

from s3_io import BUCKET, make_client, upload_json

GREENHOUSE_URL = "https://boards-api.greenhouse.io/v1/boards/{board_token}/jobs"
BOARD_TOKENS = ["stripe", "instacart", "faire"]
SOURCE = "greenhouse"


def fetch_greenhouse_jobs(board_token):
    """Return the list of job postings on one company's Greenhouse board."""

    url = GREENHOUSE_URL.format(board_token=board_token) #building the URL by putting board_token into GREENHOUSE_URL
    response = requests.get(url, timeout=10) #send a GET request
    response.raise_for_status() #call raise_for_status() on the response which either raises and error and stops the script or does nothing
    data = response.json() #parses the body and turns it into python data 
    return data["jobs"] #return only the "jobs" list 
 


def build_raw_key(source, board_token, run_date):
    """Return the S3 key for one source, board and day.

    Example: build_raw_key("greenhouse", "stripe", date(2026, 11, 30))
    -> "raw/greenhouse/stripe/2026-11-30.json"
    """

    return f"raw/{source}/{board_token}/{run_date.isoformat()}.json"
  


if __name__ == "__main__":
    s3 = make_client()
    today = date.today()
    for board_token in BOARD_TOKENS:
        jobs = fetch_greenhouse_jobs(board_token) # fetch the jobs for this board
        key = build_raw_key(SOURCE, board_token, today) # build the key from SOURCE, board_token and today
        upload_json(s3, BUCKET, key, jobs) #upload the jobs with upload_json(s3, BUCKET, key, jobs)
        print(f"{board_token}: {len(jobs)} jobs -> {key}") # print the board token, how many jobs, and the key

       
