# Egypt Weather Pipeline 🌦️

A Python-based ETL pipeline that collects current weather data for four Egyptian cities, stores raw API responses, validates and transforms the data, and loads clean records into Microsoft SQL Server.

The project demonstrates fundamental Data Engineering concepts, including API integration, data validation, raw data storage, duplicate handling, error handling, and SQL reporting.

## How It Works

The pipeline follows an Extract, Transform, Load (ETL) workflow:

1. **Extract:** Python uses the Open-Meteo API to retrieve current temperature data for Cairo, Alexandria, Aswan, and Luxor.

2. **Raw Storage:** The complete API response for each city is stored as JSON in the `weather_raw` table, preserving the original data.

3. **Data Validation:** The pipeline checks that the required weather data is available and that temperature and observation time values are valid.

4. **Transform & Load:** Validated data is converted into structured records and inserted into the `weather_clean` table.

5. **Duplicate Handling:** A UNIQUE constraint on city and observation time prevents duplicate records. Existing records are skipped.

6. **Error Handling:** The pipeline handles API request errors, invalid responses, missing values, and database errors without necessarily stopping the entire process.

7. **Run Logging:** Each completed pipeline run is recorded in `run_log`, including its status and the number of successfully inserted rows.

8. **SQL Reporting:** SQL aggregation queries calculate the average, maximum, and minimum recorded temperature for each city.

## Database Tables

| Table | Description |
|---|---|
| `weather_raw` | Stores original API responses as JSON |
| `weather_clean` | Stores validated and structured weather records |
| `run_log` | Tracks pipeline execution status and inserted rows |

## Technologies Used

- Python
- Requests
- PyODBC
- Microsoft SQL Server
- SQL
- Open-Meteo API
- JSON

## Project Structure

```text
Egypt-Weather-Pipeline/
│
├── Project_GitHub.py
├── schema.sql
└── README.md
```

## How to Run

1. Install the required Python libraries:

   ```bash
   pip install requests pyodbc
   ```

2. Make sure Microsoft SQL Server and the ODBC Driver 17 for SQL Server are installed.

3. Create a database named `weather_db`.

4. Execute `schema.sql` to create the required database tables.

5. Update the SQL Server connection string in `Project_GitHub.py` to match your local SQL Server instance.

6. Run the pipeline:

   ```bash
   python Project_GitHub.py
   ```

## Data Source

Weather data is provided by [Open-Meteo](https://open-meteo.com/).

---

**Project Goal:** To practice building an end-to-end ETL pipeline using Python and SQL Server while applying core Data Engineering principles.