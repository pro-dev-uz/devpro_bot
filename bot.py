"""
DevPro Bot — Asosiy entry point.
Freelancer portfolio murojaatlarini qabul qilish boti.
"""

import asyncio
import logging
import sys

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import ErrorEvent

import config
from database.db import create_pool, close_pool, init_tables

from middlewares.group_filter import GroupFilterMiddleware
from middlewares.throttle import ThrottleMiddleware
from middlewares.auth import AuthMiddleware
from middlewares.locale import LocaleMiddleware

from handlers import start, request, common

logger = logging.getLogger(__name__)


def setup_logging() -> None:
    """Logging sozlash."""
    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    ))
    # Windows da UTF-8 encoding
    if sys.platform == "win32":
        import io
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
        handler = logging.StreamHandler(sys.stdout)
        handler.setFormatter(logging.Formatter(
            "%(asctime)s | %(levelname)-8s | %(name)s | %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
        ))

    logging.basicConfig(level=logging.INFO, handlers=[handler])
    # Aiogram log darajasini pasaytirish
    logging.getLogger("aiogram").setLevel(logging.WARNING)


async def on_startup(bot: Bot) -> None:
    """Bot ishga tushganda."""
    await create_pool()
    await init_tables()

    me = await bot.me()
    logger.info("Bot ishga tushdi: @%s", me.username)

    if config.GROUP_ID:
        logger.info("Guruh ID: %d", config.GROUP_ID)
    else:
        logger.warning("GROUP_ID o'rnatilmagan! Guruhda /setgroup yozing.")


async def on_shutdown(bot: Bot) -> None:
    """Bot to'xtaganda."""
    await close_pool()
    logger.info("Bot to'xtadi.")


async def main() -> None:
    """Asosiy funksiya."""
    setup_logging()

    bot = Bot(
        token=config.BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher(storage=MemoryStorage())

    # -- Middleware stack (tartib muhim!) ----------------------
    # 1. Guruh filtri — faqat private xabarlarni o'tkazadi (/setgroup dan tashqari)
    dp.message.middleware(GroupFilterMiddleware())

    # 2. Rate limiting — spam oldini olish
    dp.message.middleware(ThrottleMiddleware())
    dp.callback_query.middleware(ThrottleMiddleware())

    # 3. Auth — foydalanuvchini DB ga yozish
    dp.message.middleware(AuthMiddleware())
    dp.callback_query.middleware(AuthMiddleware())

    # 4. Til o'rnatish
    dp.message.middleware(LocaleMiddleware())
    dp.callback_query.middleware(LocaleMiddleware())

    # -- Router stack (tartib muhim!) -------------------------
    dp.include_router(common.router)    # /help, /lang, /setgroup
    dp.include_router(start.router)     # /start, til, ism, telefon
    dp.include_router(request.router)   # Murojaat FSM

    # -- Global Error Handler ---------------------------------
    @dp.error()
    async def global_error_handler(event: ErrorEvent) -> bool:
        """Barcha kutilmagan xatolarni tutib, log qilish."""
        logger.error(
            "Handler xatosi: %s\nUpdate: %s",
            event.exception,
            event.update,
            exc_info=event.exception,
        )
        try:
            update = event.update
            if update.message:
                await update.message.answer("Xatolik yuz berdi. Keyinroq urinib ko'ring.")
            elif update.callback_query:
                await update.callback_query.answer(
                    "Xatolik yuz berdi.", show_alert=True
                )
        except Exception:
            pass
        return True

    # -- Lifecycle --------------------------------------------
    dp.startup.register(on_startup)
    dp.shutdown.register(on_shutdown)

    logger.info("DevPro Bot ishga tushmoqda...")
    await dp.start_polling(
        bot,
        allowed_updates=dp.resolve_used_update_types(),
    )


if __name__ == "__main__":
    asyncio.run(main())
