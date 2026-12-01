-- Storage integration: lets Snowflake assume an AWS IAM role to read
-- s3://jobwatch-raw/raw/ (read-only; permissions live in the IAM policy).
-- Requires ACCOUNTADMIN (or the CREATE INTEGRATION privilege).
-- Do not use CREATE OR REPLACE: it would generate a new external ID
-- and break the role's trust policy until it is updated again.

USE ROLE ACCOUNTADMIN;

CREATE STORAGE INTEGRATION jobwatch_s3_int
  TYPE = EXTERNAL_STAGE
  STORAGE_PROVIDER = 'S3'
  ENABLED = TRUE
  STORAGE_AWS_ROLE_ARN = 'arn:aws:iam::998325390226:role/jobwatch-snowflake-role'
  STORAGE_ALLOWED_LOCATIONS = ('s3://jobwatch-raw/raw/')
  COMMENT = 'Read-only access to s3://jobwatch-raw/raw/ for jobwatch';

-- Shows the values to put in the IAM role's trust policy:
-- STORAGE_AWS_IAM_USER_ARN and STORAGE_AWS_EXTERNAL_ID.
DESC INTEGRATION jobwatch_s3_int;