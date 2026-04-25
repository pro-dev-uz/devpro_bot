"""
Barcha keyboard va tugmalar.
"""

from aiogram.types import (
    ReplyKeyboardMarkup,
    KeyboardButton,
    InlineKeyboardMarkup,
    InlineKeyboardButton,
    ReplyKeyboardRemove,
)
from locales import t

REMOVE_KB = ReplyKeyboardRemove()


# -- Til tanlash (Inline) ------------------------------------
def language_kb() -> InlineKeyboardMarkup:
    """Til tanlash tugmalari."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(text="🇺🇿 O'zbekcha", callback_data="lang:uz"),
            InlineKeyboardButton(text="🇷🇺 Русский", callback_data="lang:ru"),
            InlineKeyboardButton(text="🇬🇧 English", callback_data="lang:en"),
        ]
    ])


# -- Telefon ulashish (Reply) --------------------------------
def phone_kb(lang: str = "uz") -> ReplyKeyboardMarkup:
    """Telefon raqam ulashish tugmasi."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=t("phone_share", lang), request_contact=True)],
        ],
        resize_keyboard=True,
        one_time_keyboard=True,
    )


# -- Asosiy menyu (Reply) ------------------------------------
def main_menu_kb(lang: str = "uz") -> ReplyKeyboardMarkup:
    """Asosiy menyu — 5 ta xizmat + til o'zgartirish."""
    return ReplyKeyboardMarkup(
        keyboard=[
            [
                KeyboardButton(text=t("btn_bot", lang)),
                KeyboardButton(text=t("btn_website", lang)),
            ],
            [
                KeyboardButton(text=t("btn_app", lang)),
                KeyboardButton(text=t("btn_suggestion", lang)),
            ],
            [
                KeyboardButton(text=t("btn_complaint", lang)),
            ],
            [
                KeyboardButton(text=t("btn_change_lang", lang)),
            ],
        ],
        resize_keyboard=True,
    )


# -- Qo'shimcha ma'lumot (Inline) ----------------------------
def extra_info_kb(lang: str = "uz") -> InlineKeyboardMarkup:
    """Qo'shimcha ma'lumot yoki yuborish."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text=t("btn_add_extra", lang),
                callback_data="request:add_extra",
            ),
            InlineKeyboardButton(
                text=t("btn_send", lang),
                callback_data="request:send_now",
            ),
        ],
        [
            InlineKeyboardButton(
                text=t("btn_cancel", lang),
                callback_data="request:cancel",
            ),
        ],
    ])


# -- Bekor qilish (Inline) -----------------------------------
def cancel_kb(lang: str = "uz") -> InlineKeyboardMarkup:
    """Bekor qilish tugmasi."""
    return InlineKeyboardMarkup(inline_keyboard=[
        [
            InlineKeyboardButton(
                text=t("btn_cancel", lang),
                callback_data="request:cancel",
            ),
        ],
    ])


# -- Kategoriya → callback_data mapping -----------------------
CATEGORY_MAP = {
    "btn_bot": "bot",
    "btn_website": "website",
    "btn_app": "app",
    "btn_suggestion": "suggestion",
    "btn_complaint": "complaint",
}


def get_category_from_text(text: str, lang: str) -> str | None:
    """Menyu tugmasi matnidan kategoriyani aniqlash."""
    for key, category in CATEGORY_MAP.items():
        if text == t(key, lang):
            return category
    return None


def get_category_display(category: str, lang: str) -> str:
    """Kategoriya nomini chiroyli ko'rsatish."""
    display_map = {
        "bot": t("btn_bot", lang),
        "website": t("btn_website", lang),
        "app": t("btn_app", lang),
        "suggestion": t("btn_suggestion", lang),
        "complaint": t("btn_complaint", lang),
    }
    return display_map.get(category, category)
