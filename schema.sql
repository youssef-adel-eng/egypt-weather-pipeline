-- CREATE TABLE weather_raw (
--     id INT IDENTITY(1,1) PRIMARY KEY,
--     city VARCHAR(50),
--     raw_json NVARCHAR(MAX),
--     fetched_at DATETIME2 DEFAULT GETDATE()
-- )
-- SELECT * FROM weather_raw

-- CREATE TABLE weather_clean (
--     id INT IDENTITY(1,1) PRIMARY KEY,
--     city VARCHAR(50),
--     observed_at DATETIME2,
--     temperature_c DECIMAL(5,1),
--     CONSTRAINT uq_weather UNIQUE (city, observed_at)
-- )
-- SELECT * FROM weather_clean
-- CREATE TABLE run_log(
--     id INT IDENTITY (1,1) PRIMARY KEY,
--     run_at DATETIME2 ,
--     status VARCHAR(200),
--     rows_inserted INT
-- --)
-- ALTER TABLE run_log ADD CONSTRAINT df_run_at DEFAULT GETDATE() FOR run_at;

-- UPDATE run_log SET run_at = GETDATE() WHERE run_at IS NULL;
SELECT * FROM run_log

SELECT
    city,
    MAX(temperature_c) AS max_city,
    MIN(temperature_c) AS min_city,
    AVG(temperature_c) AS avg_city
FROM weather_clean
GROUP BY city