from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
from locales import get_text

def cancel_keyboard(user_id: int) -> ReplyKeyboardMarkup:
    return ReplyKeyboardMarkup(
        keyboard=[
            [KeyboardButton(text=get_text(user_id, "btn_cancel"))]
        ],
        resize_keyboard=True
    )
