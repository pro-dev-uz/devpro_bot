"""
Users CRUD operatsiyalari.
"""

import logging
from database import db as _db_mod

logger = logging.getLogger(__name__)


async def upsert_user(
    user_id: int,
    username: str | None = None,
    full_name: str | None = None,
    language: str | None = None,
) -> dict:
    """Foydalanuvchini yaratish yoki yangilash."""
    conn = _db_mod.db
    # Avval mavjudmi tekshirish
    cursor = await conn.execute(
        "SELECT * FROM users WHERE user_id = ?;", (user_id,)
    )
    row = await cursor.fetchone()

    if row:
        # Yangilash
        await conn.execute(
            """UPDATE users SET
                username = COALESCE(?, username),
                full_name = COALESCE(?, full_name),
                last_active_at = datetime('now')
            WHERE user_id = ?;""",
            (username, full_name, user_id),
        )
        await conn.commit()
        cursor = await conn.execute(
            "SELECT * FROM users WHERE user_id = ?;", (user_id,)
        )
        row = await cursor.fetchone()
    else:
        # Yaratish
        await conn.execute(
            """INSERT INTO users (user_id, username, full_name, language)
            VALUES (?, ?, ?, ?);""",
            (user_id, username, full_name, language or "uz"),
        )
        await conn.commit()
        cursor = await conn.execute(
            "SELECT * FROM users WHERE user_id = ?;", (user_id,)
        )
        row = await cursor.fetchone()

    return dict(row)


async def get_user(user_id: int) -> dict | None:
    """Foydalanuvchini ID bo'yicha olish."""
    conn = _db_mod.db
    cursor = await conn.execute(
        "SELECT * FROM users WHERE user_id = ?;", (user_id,)
    )
    row = await cursor.fetchone()
    return dict(row) if row else None


async def update_language(user_id: int, language: str) -> None:
    """Foydalanuvchi tilini o'zgartirish."""
    conn = _db_mod.db
    await conn.execute(
        "UPDATE users SET language = ? WHERE user_id = ?;",
        (language, user_id),
    )
    await conn.commit()


async def update_phone(user_id: int, phone: str) -> None:
    """Foydalanuvchi telefonini saqlash."""
    conn = _db_mod.db
    await conn.execute(
        "UPDATE users SET phone = ? WHERE user_id = ?;",
        (phone, user_id),
    )
    await conn.commit()


async def update_name(user_id: int, name: str) -> None:
    """Foydalanuvchi ismini saqlash."""
    conn = _db_mod.db
    await conn.execute(
        "UPDATE users SET full_name = ? WHERE user_id = ?;",
        (name, user_id),
    )
    await conn.commit()


async def set_registered(user_id: int) -> None:
    """Foydalanuvchini ro'yxatdan o'tgan deb belgilash."""
    conn = _db_mod.db
    await conn.execute(
        "UPDATE users SET is_registered = 1 WHERE user_id = ?;",
        (user_id,),
    )
    await conn.commit()


async def get_user_count() -> int:
    """Jami foydalanuvchilar soni."""
    conn = _db_mod.db
    cursor = await conn.execute("SELECT COUNT(*) FROM users;")
    row = await cursor.fetchone()
    return row[0]
