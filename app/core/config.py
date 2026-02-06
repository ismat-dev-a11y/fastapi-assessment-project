import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

SECRET_KEY = os.getenv("SECRET_KEY")
ALGORITHM = os.getenv("ALGORITHM", "HS256")
ACCESS_TOKEN_EXPIRE_MINUTES = 5000
if not DATABASE_URL:
    raise RuntimeError("DATABASE_URL is not set in .env")

if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is not set in .env")
