import os
import psycopg
from dotenv import load_dotenv
from pathlib import Path

# Define project root
project_root = Path(__file__).resolve().parents[2]

# Load environment variables
load_dotenv(project_root / ".env")


# Create database connection
def get_connection():
    return psycopg.connect(
        host=os.getenv("DB_HOST"),
        port=os.getenv("DB_PORT"),
        dbname=os.getenv("DB_NAME"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD")
    )

