"""
DevPro Bot konfiguratsiyasi.
Barcha maxfiy ma'lumotlar .env fayldan yuklanadi.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).parent

# -- BOT -------------------------------------------------------
BOT_TOKEN: str = os.getenv("BOT_TOKEN", "")
if not BOT_TOKEN:
    raise RuntimeError("BOT_TOKEN .env faylda topilmadi!")

# -- GURUH (murojaatlar yuboriladigan) -------------------------
GROUP_ID: int = int(os.getenv("GROUP_ID") or "0")

# group_id.txt dan o'qish (auto-detect uchun)
_gid_file = BASE_DIR / "group_id.txt"
if GROUP_ID == 0 and _gid_file.exists():
    try:
        GROUP_ID = int(_gid_file.read_text().strip())
    except (ValueError, OSError):
        pass

# -- ADMINLAR ---------------------------------------------------
BOT_ADMINS: list[int] = [
    int(x) for x in os.getenv("BOT_ADMINS", "").split(",") if x.strip()
]

# -- DATABASE ---------------------------------------------------
DB_PATH: str = str(BASE_DIR / "data" / "devpro.db")

# -- RATE LIMITING ----------------------------------------------
RATE_LIMIT_PER_SEC: int = 2
RATE_LIMIT_PER_10SEC: int = 10
RATE_WARNING_COOLDOWN: float = 30

# -- TIL -------------------------------------------------------
DEFAULT_LANGUAGE: str = "uz"
SUPPORTED_LANGUAGES: list[str] = ["uz", "ru", "en"]
