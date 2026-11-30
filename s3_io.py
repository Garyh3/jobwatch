"""Upload JSON data to S3 and read it back."""
import json

import boto3

BUCKET = "jobwatch-raw"
PROFILE = "jobwatch"
REGION = "us-east-1"


def make_client(profile=PROFILE, region=REGION):
    """Return an S3 client that uses the named AWS CLI profile."""
    session = boto3.Session(profile_name=profile, region_name=region)
    return session.client("s3")


def upload_json(client, bucket, key, data):
    """Save `data` (a list or dict) to s3://bucket/key as JSON."""
    json_string = json.dumps(data)

    client.put_object(
        Bucket=bucket,
        Key=key,
        Body=json_string,
        ContentType="application/json"
    )


def read_json(client, bucket, key):
    """Download s3://bucket/key and return it as Python data."""

    response = client.get_object(
        Bucket = bucket,
        Key = key
    )

    raw_data = response["Body"].read()
    data = json.loads(raw_data)
    return data



if __name__ == "__main__":
    postings = [
        {"company": "Acme", "title": "Junior Data Engineer", "location": "Toronto, ON"},
        {"company": "Globex", "title": "Data Engineering Intern", "location": "Remote"},
    ]
    key = "raw/sample/postings.json"
    s3 = make_client()
    upload_json(s3, BUCKET, key, postings)
    result = read_json(s3, BUCKET, key)
    print(result)
    print("Match:", result == postings)