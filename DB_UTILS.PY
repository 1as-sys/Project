
import sqlite3
from pathlib import Path
DB_PATH = Path(__file__).parents[1] / "DB" / "RESTAURANT.DB"

def get_connection():
    return sqlite3.connect(DB_PATH)
