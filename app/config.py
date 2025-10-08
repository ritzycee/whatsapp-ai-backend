import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:example@db:5432/whatsapp")
REDIS_URL = os.getenv("REDIS_URL", "redis://redis:6379/0")
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
OPENAI_MODEL = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
PLATFORM_VERIFY_TOKEN = os.getenv("PLATFORM_VERIFY_TOKEN", "replace_me_verify_token")
META_BASE_URL = os.getenv("META_BASE_URL", "https://graph.facebook.com/v15.0")
