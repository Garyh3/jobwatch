-- RAW table (one VARIANT row per posting) loaded from the Greenhouse stage
USE ROLE ACCOUNTADMIN;
USE WAREHOUSE COMPUTE_WH;
USE SCHEMA JOBWATCH.RAW;

CREATE TABLE IF NOT EXISTS greenhouse_postings (
  posting     VARIANT,
  source_file STRING,
  loaded_at   TIMESTAMP_LTZ DEFAULT CURRENT_TIMESTAMP()
);

COPY INTO greenhouse_postings (posting, source_file)
FROM (
  SELECT $1, METADATA$FILENAME
  FROM @greenhouse_stage
)
FILE_FORMAT = (FORMAT_NAME = 'json_array_format');

SELECT COUNT(*) FROM greenhouse_postings;