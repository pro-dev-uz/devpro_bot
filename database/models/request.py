"""
Requests CRUD operatsiyalari.
"""

import logging
from database import db as _db_mod

logger = logging.getLogger(__name__)


async def create_request(
    user_id: int,
    category: str,
    description: str,
    extra_info: str | None = None,
    group_msg_id: int | None = None,
) -> dict:
    """Yangi murojaat yaratish."""
    conn = _db_mod.db
    cursor = await conn.execute(
        """INSERT INTO requests (user_id, category, description, extra_info, group_msg_id)
        VALUES (?, ?, ?, ?, ?);""",
        (user_id, category, description, extra_info, group_msg_id),
    )
    await conn.commit()

    # Yaratilgan murojaatni olish
    cursor = await conn.execute(
        "SELECT * FROM requests WHERE request_id = ?;",
        (cursor.lastrowid,),
    )
    row = await cursor.fetchone()
    return dict(row)


async def get_request(request_id: int) -> dict | None:
    """Murojaatni ID bo'yicha olish."""
    conn = _db_mod.db
    cursor = await conn.execute(
        "SELECT * FROM requests WHERE request_id = ?;", (request_id,)
    )
    row = await cursor.fetchone()
    return dict(row) if row else None


async def count_today_requests(user_id: int) -> int:
    """Bugungi murojaatlar sonini olish."""
    conn = _db_mod.db
    cursor = await conn.execute(
        """SELECT COUNT(*) FROM requests
        WHERE user_id = ?
          AND created_at >= date('now');""",
        (user_id,),
    )
    row = await cursor.fetchone()
    return row[0]


async def get_request_count() -> int:
    """Jami murojaatlar soni."""
    conn = _db_mod.db
    cursor = await conn.execute("SELECT COUNT(*) FROM requests;")
    row = await cursor.fetchone()
    return row[0]
