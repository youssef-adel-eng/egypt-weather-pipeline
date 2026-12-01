# Egypt Weather Pipeline

A small data pipeline that collects the current temperature for four Egyptian cities, stores it in SQL Server, cleans it, and builds a simple report.

## How it works

1. Extract: Python calls the Open-Meteo API for Cairo, Alexandria, Aswan and Luxor.
2. Raw table: the full API response is saved as it is in `weather_raw`.
3. Clean table: the city, time and temperature are saved in `weather_clean`. A UNIQUE rule on city and time stops duplicate rows.
4. Run log: every successful run is recorded in `run_log` with its status and the number of rows inserted.
5. Report: one SQL query shows the average, highest and lowest temperature per city.

## Tools

Python, requests, pyodbc, SQL Server, Open-Meteo API

## How to run

1. Install the libraries: `pip install requests pyodbc`
2. Create a database called `weather_db`, then run `schema.sql` to create the three tables.
3. Run `Project_GitHub.py`