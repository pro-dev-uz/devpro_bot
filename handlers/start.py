"""
/start buyrug'i — til tanlash.
Ism va telefon kiritish endi kategoriya tanlagandan keyin so'raladi (request.py da).
"""

import logging

from aiogram import Router, F
from aiogram.filters import CommandStart
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext

from locales import t
from keyboards import language_kb, main_menu_kb
from database.models.user import update_language

logger = logging.getLogger(__name__)
router = Router(name="start")


# -- /start ---------------------------------------------------
@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext, lang: str) -> None:
    """Botni ishga tushirish — til tanlash."""
    await state.clear()

    # Til tanlash
    await message.answer(
        t("choose_lang", lang),
        reply_markup=language_kb(),
    )


# -- Til tanlash callback -------------------------------------
@router.callback_query(F.data.startswith("lang:"))
async def language_selected(
    callback: CallbackQuery, state: FSMContext
) -> None:
    """Til tanlandi — welcome + menyu ko'rsatish."""
    lang = callback.data.split(":")[1]

    if lang not in ("uz", "ru", "en"):
        await callback.answer("Invalid language!", show_alert=True)
        return

    await update_language(callback.from_user.id, lang)
    await state.clear()

    # Welcome xabar + menyu darhol ko'rinadi
    await callback.message.edit_text(t("welcome", lang))
    await callback.message.answer(
        t("main_menu", lang),
        reply_markup=main_menu_kb(lang),
    )
    await callback.answer()
