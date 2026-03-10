import sqlite3
import datetime

conn = sqlite3.connect("urban_environment.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS air_quality (
    timestamp TEXT,
    temperature REAL,
    humidity REAL,
    pressure REAL,
    pm25 REAL
)
""")

def log_data(temp, humidity, pressure, pm25):
    cursor.execute("""
    INSERT INTO air_quality VALUES (?, ?, ?, ?, ?)
    """, (
        datetime.datetime.now(),
        temp,
        humidity,
        pressure,
        pm25
    ))
    conn.commit()

if __name__ == "__main__":
    log_data(29.3, 42.1, 1009.8, 17.4)
    print("Sample urban environment record written.")
