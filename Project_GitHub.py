import requests
import pyodbc
import json
from datetime import datetime
url = "https://api.open-meteo.com/v1/forecast?latitude=30.0444&longitude=31.2357&current=temperature_2m&timezone=Africa/Cairo"

response = requests.get(url)
data = response.json()
print(data)

conn = pyodbc.connect(
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=localhost\YOUSSEF;"
    "DATABASE=weather_db;"
    "Trusted_Connection=yes;"
)
cursor = conn.cursor()
print(data["current"]["temperature_2m"])

cursor.execute(
    "INSERT INTO weather_raw (city, raw_json) VALUES (?, ?)",
    ("Cairo", json.dumps(data, ensure_ascii=False))
)
conn.commit()

cities = [
    ("Cairo", 30.0444, 31.2357),
    ("Alexandria", 31.2001, 29.9187),
    ("Aswan", 24.0889, 32.8998),
    ("Luxor", 25.6872, 32.6396),
]
rows = 0
for city, lat, lon in cities:
    url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m&timezone=Africa/Cairo"
    response = requests.get(url)
    data = response.json()
    observed_at = datetime.fromisoformat(data["current"]["time"])
    try:
        cursor.execute(
            "INSERT INTO weather_clean (city, observed_at, temperature_c) VALUES (?,?, ?)",
            (city, observed_at, data["current"]["temperature_2m"])
        )
        rows += 1
    except pyodbc.IntegrityError:
        pass

cursor.execute(
    "INSERT INTO run_log (status, rows_inserted) VALUES (?, ?)",
    ("success", rows)
)
conn.commit()


