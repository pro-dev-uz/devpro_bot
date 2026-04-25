"""
FSM holatlari (States).
Yagona flow: Kategoriya → Ism → Telefon → Tavsif → Qo'shimcha → Guruhga
"""

from aiogram.fsm.state import State, StatesGroup


class RequestStates(StatesGroup):
    """Murojaat qoldirish holatlari."""
    entering_name = State()
    entering_phone = State()
    entering_description = State()
    entering_extra = State()
