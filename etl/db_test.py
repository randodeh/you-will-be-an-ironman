import os

from dotenv import load_dotenv
from pymongo import MongoClient
from sqlalchemy import create_engine, text

load_dotenv()

# PostgreSQL
engine = create_engine(os.getenv("POSTGRES_URL"))
with engine.connect() as conn:
    version = conn.execute(text("SELECT version()")).scalar()
    db_name = conn.execute(text("SELECT current_database()")).scalar()
print(f"Postgres OK: connected to '{db_name}' ({version.split(',')[0]})")

# MongoDB
client = MongoClient(os.getenv("MONGO_URL"), serverSelectionTimeoutMS=5000)
client.admin.command("ping")
print(f"MongoDB OK: server {client.server_info()['version']}, database '{os.getenv('MONGO_DB')}'")
