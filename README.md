# jobwatch

**Goal:** collect junior tech job postings in Canada from employers' job boards every day. This is a work in progress.

**What exists so far:**

- `utils.py`: helpers for filtering and summarizing postings (title normalization, remote detection, keyword matching, counts by company).
- `s3_io.py`: uploads job-posting data as JSON to Amazon S3 with boto3 and reads it back.
- `ingest.py`: pulls job postings from the public Greenhouse job-board API (`requests`) for a list of companies and saves the raw JSON to S3 under date-partitioned keys: `raw/greenhouse/<board_token>/<YYYY-MM-DD>.json`.

## How to run

You need Python 3, the AWS CLI and an AWS account with an S3 bucket.

### 1. Set up the environment

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 2. Set up AWS credentials

The code uses an AWS CLI profile named `jobwatch`. Create it once:

```bash
aws configure --profile jobwatch
```

Keys are stored in `~/.aws`. The IAM user needs only `s3:ListBucket` on the bucket and `s3:GetObject` and `s3:PutObject` on its objects. The bucket name and region are set at the top of `s3_io.py`.

### 3. Run

```bash
python s3_io.py      # uploads two sample postings to S3, reads them back, prints "Match: True"
python ingest.py     # fetches today's postings for each board in BOARD_TOKENS and saves them to S3
python -m pytest -v  # runs all tests
```

`test_s3_io.py` is an integration test: it writes to the real bucket (key `test/roundtrip.json`) and needs the `jobwatch` profile. `test_utils.py` and `test_ingest.py` run offline.

