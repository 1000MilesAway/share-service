import os
from dotenv import load_dotenv

load_dotenv()

IS_PROD = os.getenv("IS_PROD", "").strip().lower() in {"1", "true", "yes", "on"}
if IS_PROD:
    API_URL = os.getenv('API_URL', 'http://music-api:8000')
else:
    API_URL = os.getenv('API_URL', 'http://localhost:8000')

ACCESS_TOKEN = os.getenv('API_ACCESS_TOKEN', 'token')
