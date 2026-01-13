import sqlite3
from pathlib import Path

# ensure folder exists
Path("data").mkdir(exist_ok=True)

db_path = "data/facepass.db"

conn = sqlite3.connect(db_path)
conn.close()

print("Database created at:", db_path)
