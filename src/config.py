import os
from dotenv import load_dotenv

load_dotenv()

DB_DIR = "./chroma_db_storage"
PDF_PATH = "./data_source/prospectus_split.pdf"

HF_TOKEN = os.getenv("HF_TOKEN")
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
BASE_URL = "https://openrouter.ai/api/v1"
MODEL_NAME = "arcee-ai/trinity-large-preview:free"
