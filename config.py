import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")
ADMIN_BOT_TOKEN = os.getenv("ADMIN_BOT_TOKEN")
ADMIN_CHAT_IDS_STR = os.getenv("ADMIN_CHAT_IDS", "")
ADMIN_CHAT_IDS = [chat_id.strip() for chat_id in ADMIN_CHAT_IDS_STR.split(",") if chat_id.strip()]

if not BOT_TOKEN:
    raise ValueError("BOT_TOKEN is not set in environment variables.")

if not ADMIN_CHAT_IDS:
    raise ValueError("ADMIN_CHAT_IDS is not set in environment variables.")

