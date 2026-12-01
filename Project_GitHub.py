
import requests
import pyodbc
import json
from datetime import datetime

# 1. Database Connection
conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost\\YOUSSEF;"
    "DATABASE=weather_db;"
    "Trusted_Connection=yes;"
)

cursor = conn.cursor()

# 2. Cities
cities = [
    ("Cairo", 30.0444, 31.2357),
    ("Alexandria", 31.2001, 29.9187),
    ("Aswan", 24.0889, 32.8998),
    ("Luxor", 25.6872, 32.6396),
]

rows = 0
failed = 0
duplicates = 0

# 3. Extract, Raw, Transform, Clean
try:
    for city, lat, lon in cities:

        try:
            url = (
                f"https://api.open-meteo.com/v1/forecast"
                f"?latitude={lat}&longitude={lon}"
                f"&current=temperature_2m"
                f"&timezone=Africa/Cairo"
            )

            # Extract
            response = requests.get(url, timeout=30)
            response.raise_for_status()
            data = response.json()

            # Raw Storage
            cursor.execute(
                """
                INSERT INTO weather_raw (city, raw_json)
                VALUES (?, ?)
                """,
                (city, json.dumps(data, ensure_ascii=False))
            )

            conn.commit()

            # Validate Data
            current = data.get("current")

            if not isinstance(current, dict):
                raise ValueError("Missing current weather data")

            temperature = current.get("temperature_2m")
            observed_time = current.get("time")

            if temperature is None or observed_time is None:
                raise ValueError("Missing temperature or observation time")

            if isinstance(temperature, bool) or not isinstance(
                temperature, (int, float)
            ):
                raise ValueError("Invalid temperature value")

            observed_at = datetime.fromisoformat(observed_time)

            # Clean Storage
            try:
                cursor.execute(
                    """
                    INSERT INTO weather_clean
                    (city, observed_at, temperature_c)
                    VALUES (?, ?, ?)
                    """,
                    (city, observed_at, temperature)
                )

                conn.commit()
                rows += 1

                print(f"{city}: Successfully inserted")

            except pyodbc.IntegrityError:
                conn.rollback()
                duplicates += 1

                print(f"{city}: Duplicate record skipped")

        except (requests.RequestException, ValueError,
                KeyError, TypeError, pyodbc.Error) as e:

            conn.rollback()
            failed += 1

            print(f"{city}: Failed - {e}")

    # 4. Run Logging
    status = "success" if failed == 0 else "partial_failure"

    cursor.execute(
        """
        INSERT INTO run_log (status, rows_inserted)
        VALUES (?, ?)
        """,
        (status, rows)
    )

    conn.commit()

    print("\n========== PIPELINE REPORT ==========")
    print(f"Rows inserted: {rows}")
    print(f"Duplicates skipped: {duplicates}")
    print(f"Failed cities: {failed}")
    print(f"Pipeline status: {status}")

except Exception as e:
    conn.rollback()
    print(f"Pipeline Error: {e}")

finally:
    cursor.close()
    conn.close()
    print("Database connection closed.")
