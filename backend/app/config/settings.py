from dotenv import load_dotenv
import os

load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://mongo:27017")
DB_NAME = os.getenv("DB_NAME", "docgen")

LOG_DIR = os.getenv("LOG_DIR", "/app/logs")
DOCS_FOLDER = "docs"
