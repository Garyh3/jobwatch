-- Checks that Snowflake can assume jobwatch-snowflake-role through
-- JOBWATCH_S3_INT. Run after updating the role's trust policy.
-- The integration name is case-sensitive (stored in uppercase).

USE ROLE ACCOUNTADMIN;

-- Expected: "status":"success"
SELECT SYSTEM$VALIDATE_STORAGE_INTEGRATION(
  'JOBWATCH_S3_INT',
  's3://jobwatch-raw/raw/greenhouse/stripe/',
  '2026-11-30.json',
  'read'
);

-- Expected: "status":"success"
SELECT SYSTEM$VALIDATE_STORAGE_INTEGRATION(
  'JOBWATCH_S3_INT',
  's3://jobwatch-raw/raw/greenhouse/stripe/',
  '2026-11-30.json',
  'list'
);

-- Expected: "status":"failure" with Access Denied.
-- Proves the role is read-only by design.
SELECT SYSTEM$VALIDATE_STORAGE_INTEGRATION(
  'JOBWATCH_S3_INT',
  's3://jobwatch-raw/raw/greenhouse/stripe/',
  'validate_write.txt',
  'write'
);