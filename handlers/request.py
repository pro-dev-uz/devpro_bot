"""
Murojaat qoldirish FSM handleri.
Flow: Kategoriya → (Ism → Telefon agar yangi user) → Tavsif → Qo'shimcha → Guruhga
"""

import re
import logging
from datetime import datetime, timezone, timedelta

from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery
from aiogram.fsm.context import FSMContext
from aiogram.filters import StateFilter

import config
from states import RequestStates
from locales import t
from keyboards import (
    main_menu_kb,
    extra_info_kb,
    cancel_kb,
    phone_kb,
    get_category_from_text,
    get_category_display,
    REMOVE_KB,
)
from database.models.request import create_request, count_today_requests
from database.models.user import get_user, update_name, update_phone, set_registered

# Kunlik murojaat limiti
_DAILY_LIMIT = 20

logger = logging.getLogger(__name__)
router = Router(name="request")

# Toshkent vaqt zonasi (UTC+5)
_TZ_UZB = timezone(timedelta(hours=5))

def _validate_phone(text: str) -> str | None:
    """Telefon raqamni istalgan formatda qabul qilish va +998XXXXXXXXX ga aylantirish.

    Qabul qiladigan formatlar:
        901234567, 90 123 45 67, +998901234567, 998901234567,
        +998 90 123-45-67, 8998901234567, (90) 123-45-67 va h.k.
    """
    # Faqat raqamlarni ajratib olish
    digits = re.sub(r"\D", "", text.strip())

    # 9 raqam: 90XXXXXXX — faqat operator kodi + raqam
    if len(digits) == 9 and digits[0] in "3456789":
        return f"+998{digits}"

    # 12 raqam: 998XXXXXXXXX
    if len(digits) == 12 and digits.startswith("998"):
        return f"+{digits}"

    # 13 raqam: 8998XXXXXXXXX (8-ka bilan boshlangan)
    if len(digits) == 13 and digits.startswith("8998"):
        return f"+{digits[1:]}"

    return None


def _get_group_id() -> int:
    """Joriy group_id ni olish."""
    if config.GROUP_ID:
        return config.GROUP_ID
    gid_file = config.BASE_DIR / "group_id.txt"
    if gid_file.exists():
        try:
            gid = int(gid_file.read_text().strip())
            config.GROUP_ID = gid
            return gid
        except (ValueError, OSError):
            pass
    return 0


# ═══════════════════════════════════════════════════════════════
# 1. KATEGORIYA TANLASH (faqat FSM state bo'lmaganda)
# ═══════════════════════════════════════════════════════════════
@router.message(StateFilter(None), F.text)
async def category_selected(
    message: Message, state: FSMContext, lang: str, db_user: dict
) -> None:
    """Menyu tugmasi bosildi — kategoriya tanlash."""
    # Til o'zgartirish tugmalari — bu handler emas
    for check_lang in ("uz", "ru", "en"):
        if message.text == t("btn_change_lang", check_lang):
            return

    # Kategoriyani aniqlash (3 ta tildan tekshirish)
    category = None
    for check_lang in ("uz", "ru", "en"):
        category = get_category_from_text(message.text, check_lang)
        if category:
            break

    if not category:
        return

    # Kunlik limit tekshirish
    today_count = await count_today_requests(message.from_user.id)
    if today_count >= _DAILY_LIMIT:
        await message.answer(t("daily_limit", lang, limit=_DAILY_LIMIT))
        return

    # Kategoriyani saqlash
    await state.update_data(category=category)

    # Agar ro'yxatdan o'tmagan — ism so'rash
    if not db_user.get("is_registered") or not db_user.get("phone"):
        await state.set_state(RequestStates.entering_name)
        await message.answer(
            t("ask_name", lang),
            reply_markup=REMOVE_KB,
        )
        return

    # Ro'yxatdan o'tgan — darhol tavsif so'rash
    await state.set_state(RequestStates.entering_description)
    category_display = get_category_display(category, lang)
    await message.answer(
        t("category_selected", lang, category=category_display),
        reply_markup=REMOVE_KB,
    )


# ═══════════════════════════════════════════════════════════════
# 2. ISM KIRITISH
# ═══════════════════════════════════════════════════════════════
@router.message(RequestStates.entering_name)
async def name_entered(message: Message, state: FSMContext, lang: str) -> None:
    """Ism kiritildi — telefon so'rash."""
    name = (message.text or "").strip()

    if len(name) < 2:
        await message.answer(t("name_too_short", lang))
        return

    if len(name) > 64:
        await message.answer(t("name_too_long", lang))
        return

    await update_name(message.from_user.id, name)
    await state.update_data(name=name)

    await message.answer(
        t("ask_phone", lang, name=name),
        reply_markup=phone_kb(lang),
    )
    await state.set_state(RequestStates.entering_phone)


# ═══════════════════════════════════════════════════════════════
# 3. TELEFON KIRITISH
# ═══════════════════════════════════════════════════════════════
@router.message(RequestStates.entering_phone, F.contact)
async def phone_contact_shared(message: Message, state: FSMContext, lang: str) -> None:
    """Telefon raqam contact orqali ulashildi."""
    phone = message.contact.phone_number
    if not phone.startswith("+"):
        phone = "+" + phone

    await update_phone(message.from_user.id, phone)
    await set_registered(message.from_user.id)

    # Tavsif so'rashga o'tish
    await message.answer(
        t("registration_done", lang),
        reply_markup=REMOVE_KB,
    )
    await state.set_state(RequestStates.entering_description)


@router.message(RequestStates.entering_phone)
async def phone_entered(message: Message, state: FSMContext, lang: str) -> None:
    """Telefon raqam qo'lda kiritildi."""
    phone = _validate_phone(message.text or "")

    if not phone:
        await message.answer(t("phone_invalid", lang))
        return

    await update_phone(message.from_user.id, phone)
    await set_registered(message.from_user.id)

    # Tavsif so'rashga o'tish
    await message.answer(
        t("registration_done", lang),
        reply_markup=REMOVE_KB,
    )
    await state.set_state(RequestStates.entering_description)


# ═══════════════════════════════════════════════════════════════
# 4. TAVSIF KIRITISH
# ═══════════════════════════════════════════════════════════════
@router.message(RequestStates.entering_description)
async def description_entered(message: Message, state: FSMContext, lang: str) -> None:
    """Tavsif kiritildi — qo'shimcha so'rash."""
    text = (message.text or "").strip()

    if not text or len(text) < 10:
        await message.answer(t("description_too_short", lang))
        return

    if len(text) > 1000:
        await message.answer(t("description_too_long", lang))
        return

    await state.update_data(description=text)

    await message.answer(
        t("ask_extra", lang),
        reply_markup=extra_info_kb(lang),
    )
    await state.set_state(RequestStates.entering_extra)


# ═══════════════════════════════════════════════════════════════
# 5. QO'SHIMCHA MA'LUMOT
# ═══════════════════════════════════════════════════════════════
@router.callback_query(RequestStates.entering_extra, F.data == "request:add_extra")
async def start_extra_info(callback: CallbackQuery, lang: str) -> None:
    """Qo'shimcha ma'lumot kiritish boshlash."""
    await callback.message.edit_text(t("ask_extra", lang))
    await callback.answer()


@router.callback_query(RequestStates.entering_extra, F.data == "request:send_now")
async def send_without_extra(
    callback: CallbackQuery, state: FSMContext, lang: str, bot: Bot
) -> None:
    """Qo'shimcha ma'lumotsiz yuborish."""
    data = await state.get_data()
    await state.clear()

    await _submit_request(
        bot=bot,
        user_id=callback.from_user.id,
        category=data["category"],
        description=data["description"],
        extra_info=None,
        lang=lang,
        message_or_callback=callback,
    )


@router.message(RequestStates.entering_extra)
async def extra_info_entered(
    message: Message, state: FSMContext, lang: str, bot: Bot
) -> None:
    """Qo'shimcha ma'lumot kiritildi — yuborish."""
    extra = (message.text or "").strip()

    if not extra:
        return

    if len(extra) > 500:
        await message.answer(t("extra_too_long", lang))
        return

    data = await state.get_data()
    await state.clear()

    await _submit_request(
        bot=bot,
        user_id=message.from_user.id,
        category=data["category"],
        description=data["description"],
        extra_info=extra,
        lang=lang,
        message_or_callback=message,
    )


# ═══════════════════════════════════════════════════════════════
# BEKOR QILISH
# ═══════════════════════════════════════════════════════════════
@router.callback_query(F.data == "request:cancel")
async def cancel_request(callback: CallbackQuery, state: FSMContext, lang: str) -> None:
    """Murojaatni bekor qilish."""
    await state.clear()
    await callback.message.edit_text(t("request_cancelled", lang))
    await callback.message.answer(
        t("main_menu", lang),
        reply_markup=main_menu_kb(lang),
    )
    await callback.answer()


# ═══════════════════════════════════════════════════════════════
# MUROJAATNI YUBORISH
# ═══════════════════════════════════════════════════════════════
async def _submit_request(
    bot: Bot,
    user_id: int,
    category: str,
    description: str,
    extra_info: str | None,
    lang: str,
    message_or_callback: Message | CallbackQuery,
) -> None:
    """Murojaatni DB ga saqlash va guruhga yuborish."""
    user = await get_user(user_id)
    if not user:
        return

    group_id = _get_group_id()

    # DB ga saqlash
    req = await create_request(
        user_id=user_id,
        category=category,
        description=description,
        extra_info=extra_info,
    )

    # Guruhga yuborish
    if group_id:
        try:
            username = user.get("username")
            tg_link = f"@{username}" if username else f'<a href="tg://user?id={user_id}">Profil</a>'
            now = datetime.now(_TZ_UZB).strftime("%Y-%m-%d %H:%M")

            group_text = t(
                "group_new_request", "uz",
                request_id=req["request_id"],
                name=user.get("full_name", "—"),
                phone=user.get("phone", "—"),
                tg_link=tg_link,
                user_id=user_id,
                category=get_category_display(category, "uz"),
                description=description,
                extra=extra_info or "—",
                time=now,
            )

            await bot.send_message(chat_id=group_id, text=group_text)
        except Exception as e:
            logger.error("Guruhga yuborishda xato: %s", e)

    # Klientga tasdiqlash
    category_display = get_category_display(category, lang)
    confirm_text = t(
        "request_sent", lang,
        request_id=req["request_id"],
        category=category_display,
    )

    if isinstance(message_or_callback, CallbackQuery):
        await message_or_callback.message.edit_text(confirm_text)
        await message_or_callback.message.answer(
            t("main_menu", lang),
            reply_markup=main_menu_kb(lang),
        )
        await message_or_callback.answer()
    else:
        await message_or_callback.answer(confirm_text)
        await message_or_callback.answer(
            t("main_menu", lang),
            reply_markup=main_menu_kb(lang),
        )
