"""
Umumiy handlerlar — /help, /lang, til o'zgartirish, /setgroup.
"""

import logging
from pathlib import Path

from aiogram import Router, F
from aiogram.filters import Command
from aiogram.types import Message

import config
from locales import t
from keyboards import language_kb, main_menu_kb

logger = logging.getLogger(__name__)
router = Router(name="common")


# -- /help ----------------------------------------------------
@router.message(Command("help"))
async def cmd_help(message: Message, lang: str) -> None:
    """Yordam xabari."""
    await message.answer(t("help", lang))


# -- /lang ----------------------------------------------------
@router.message(Command("lang"))
async def cmd_lang(message: Message, lang: str) -> None:
    """Tilni o'zgartirish."""
    await message.answer(
        t("choose_lang", lang),
        reply_markup=language_kb(),
    )


# -- "Tilni o'zgartirish" tugmasi (ReplyKeyboard) -------------
@router.message(F.text.in_({
    t("btn_change_lang", "uz"),
    t("btn_change_lang", "ru"),
    t("btn_change_lang", "en"),
}))
async def change_lang_button(message: Message, lang: str) -> None:
    """Menyudagi til o'zgartirish tugmasi."""
    await message.answer(
        t("choose_lang", lang),
        reply_markup=language_kb(),
    )


# -- /setgroup (guruhda ishlatiladi) --------------------------
@router.message(Command("setgroup"))
async def cmd_setgroup(message: Message, lang: str) -> None:
    """Guruh ID ni saqlash."""
    # Faqat guruhda ishlaydi
    if message.chat.type == "private":
        return

    group_id = message.chat.id

    # config ga saqlash
    config.GROUP_ID = group_id

    # Faylga ham saqlash
    gid_file = config.BASE_DIR / "group_id.txt"
    try:
        gid_file.write_text(str(group_id))
    except OSError as e:
        logger.error("group_id.txt yozishda xato: %s", e)

    await message.answer(t("group_set", "uz", group_id=group_id))
    logger.info("Guruh o'rnatildi: %d", group_id)
