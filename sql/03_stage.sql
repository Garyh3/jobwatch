--  database, schema, JSON file format, external stage on the Greenhouse prefix
USE ROLE ACCOUNTADMIN;
USE WAREHOUSE COMPUTE_WH;

CREATE DATABASE IF NOT EXISTS JOBWATCH;
CREATE SCHEMA IF NOT EXISTS JOBWATCH.RAW;
USE SCHEMA JOBWATCH.RAW;

CREATE OR REPLACE FILE FORMAT json_array_format
  TYPE = JSON
  STRIP_OUTER_ARRAY = TRUE;

CREATE OR REPLACE STAGE greenhouse_stage
  URL = 's3://jobwatch-raw/raw/greenhouse/'
  STORAGE_INTEGRATION = jobwatch_s3_int
  FILE_FORMAT = json_array_format;

LIST @greenhouse_stage;

SELECT METADATA$FILENAME, $1
FROM @greenhouse_stage (FILE_FORMAT => 'json_array_format')
LIMIT 5;
