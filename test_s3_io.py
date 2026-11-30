"""Integration test: talks to the real jobwatch-raw bucket."""
import uuid 
from s3_io import BUCKET, make_client, read_json, upload_json 


TEST_KEY = "test/roundtrip.json"


def test_upload_then_read_returns_same_data():
    client = make_client()
    postings = [
        {
            "title": "Data Analyst",
            "company": "Google",
            "run_id": str(uuid.uuid4())
        },
        {
            "title": "Software Engineer",
            "company": "Amazon",
            "run_id": str(uuid.uuid4())
        }
    ]

    upload_json(client, BUCKET, TEST_KEY, postings)

    result = read_json(client, BUCKET, TEST_KEY)

    assert result == postings
  