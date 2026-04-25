"""
Ko'p tilli qo'llab-quvvatlash (i18n).
"""

from locales.uz import TEXTS as UZ
from locales.ru import TEXTS as RU
from locales.en import TEXTS as EN

_ALL = {
    "uz": UZ,
    "ru": RU,
    "en": EN,
}


def t(key: str, lang: str = "uz", **kwargs) -> str:
    """Tarjima olish. Kalit topilmasa UZ dan oladi."""
    texts = _ALL.get(lang, UZ)
    text = texts.get(key, UZ.get(key, key))
    if kwargs:
        try:
            return text.format(**kwargs)
        except (KeyError, IndexError):
            return text
    return text
