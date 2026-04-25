"""
Guruh filtri middleware.
Faqat private chatdagi xabarlarni o'tkazadi.
Guruhdan kelgan xabarlarni faqat /setgroup uchun o'tkazadi.
"""

from typing import Any, Awaitable, Callable

from aiogram import BaseMiddleware
from aiogram.types import Message


class GroupFilterMiddleware(BaseMiddleware):
    """Faqat private chatdagi xabarlarni o'tkazish."""

    async def __call__(
        self,
        handler: Callable[[Message, dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: dict[str, Any],
    ) -> Any:
        if not isinstance(event, Message):
            return await handler(event, data)

        # Private chat — o'tkazish
        if event.chat.type == "private":
            return await handler(event, data)

        # Guruhda /setgroup buyrug'i — o'tkazish
        if event.text and event.text.strip().startswith("/setgroup"):
            return await handler(event, data)

        # Qolgan guruh xabarlarini o'tkazmaslik
        return None
