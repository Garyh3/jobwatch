-- postings per company, plus reading fields out of the VARIANT column
USE ROLE ACCOUNTADMIN;
USE WAREHOUSE COMPUTE_WH;
USE SCHEMA JOBWATCH.RAW;

SELECT
  SPLIT_PART(source_file, '/', 3) AS company,
  COUNT(*) AS postings
FROM greenhouse_postings
GROUP BY company
ORDER BY postings DESC;

SELECT
  SPLIT_PART(source_file, '/', 3) AS company,
  posting:title::STRING AS title,
  posting:location:name::STRING AS location
FROM greenhouse_postings
LIMIT 10;