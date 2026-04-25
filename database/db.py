"""
SQLite database boshqaruvi (aiosqlite).
"""

import logging
import aiosqlite
from pathlib import Path

from config import DB_PATH

logger = logging.getLogger(__name__)

db: aiosqlite.Connection | None = None


async def create_pool() -> None:
    """Database ulanishni yaratish."""
    global db

    # data papkasini yaratish
    Path(DB_PATH).parent.mkdir(parents=True, exist_ok=True)

    try:
        db = await aiosqlite.connect(DB_PATH)
        db.row_factory = aiosqlite.Row
        await db.execute("PRAGMA journal_mode=WAL;")
        await db.execute("PRAGMA foreign_keys=ON;")
        logger.info("SQLite database ulandi: %s", DB_PATH)
    except Exception as e:
        logger.critical("SQLite ulanish xatosi: %s", e)
        raise


async def close_pool() -> None:
    """Database ulanishni yopish."""
    global db
    if db:
        await db.close()
        db = None
        logger.info("SQLite database yopildi.")


async def init_tables() -> None:
    """Jadvallar va indekslarni yaratish."""
    if db is None:
        raise RuntimeError("Database ulanmagan.")

    # -- Users jadvali -----------------------------------
    await db.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id         INTEGER PRIMARY KEY,
            username        TEXT,
            full_name       TEXT,
            phone           TEXT,
            language        TEXT DEFAULT 'uz',
            is_registered   INTEGER DEFAULT 0,
            created_at      TEXT DEFAULT (datetime('now')),
            last_active_at  TEXT DEFAULT (datetime('now'))
        );
    """)

    # -- Requests jadvali --------------------------------
    await db.execute("""
        CREATE TABLE IF NOT EXISTS requests (
            request_id      INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id         INTEGER NOT NULL REFERENCES users(user_id),
            category        TEXT NOT NULL,
            description     TEXT NOT NULL,
            extra_info      TEXT,
            status          TEXT DEFAULT 'new',
            group_msg_id    INTEGER,
            created_at      TEXT DEFAULT (datetime('now'))
        );
    """)

    # -- Indekslar ---------------------------------------
    await db.execute(
        "CREATE INDEX IF NOT EXISTS idx_users_last_active "
        "ON users (last_active_at);"
    )
    await db.execute(
        "CREATE INDEX IF NOT EXISTS idx_requests_user "
        "ON requests (user_id, created_at DESC);"
    )
    await db.execute(
        "CREATE INDEX IF NOT EXISTS idx_requests_status "
        "ON requests (status);"
    )

    await db.commit()
    logger.info("Jadvallar va indekslar tayyor.")
