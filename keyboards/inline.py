from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from locales import get_text

def bot_language_keyboard() -> InlineKeyboardMarkup:
    # Bu menyu tillarni tanlash uchun bo'lib, tillarning o'zi tarjima qilinmaydi, asl holida qoladi
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="🇺🇿 O'zbek tili", callback_data="setlang_uz")],
            [InlineKeyboardButton(text="🇷🇺 Русский язык", callback_data="setlang_ru")],
            [InlineKeyboardButton(text="🇬🇧 English", callback_data="setlang_en")]
        ]
    )

def main_menu_inline(user_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=get_text(user_id, "btn_courses"), callback_data="menu_languages"),
             InlineKeyboardButton(text=get_text(user_id, "btn_cert"), callback_data="menu_certificates")],
            [InlineKeyboardButton(text=get_text(user_id, "btn_faq"), callback_data="menu_faq"),
             InlineKeyboardButton(text=get_text(user_id, "btn_contact"), callback_data="menu_contact")],
            [InlineKeyboardButton(text=get_text(user_id, "btn_lang"), callback_data="menu_change_lang")]
        ]
    )

def faq_inline(user_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=get_text(user_id, "faq_q1"), callback_data="faq_1")],
            [InlineKeyboardButton(text=get_text(user_id, "faq_q2"), callback_data="faq_2")],
            [InlineKeyboardButton(text=get_text(user_id, "faq_q3"), callback_data="faq_3")],
            [InlineKeyboardButton(text=get_text(user_id, "faq_q4"), callback_data="faq_4")],
            [InlineKeyboardButton(text=get_text(user_id, "faq_q5"), callback_data="faq_5")],
            [InlineKeyboardButton(text=get_text(user_id, "btn_back_main"), callback_data="menu_main")]
        ]
    )

def languages_keyboard(user_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=get_text(user_id, "lang_english"), callback_data="lang_english")],
            [InlineKeyboardButton(text=get_text(user_id, "lang_russian"), callback_data="lang_russian")],
            [InlineKeyboardButton(text=get_text(user_id, "lang_japanese"), callback_data="lang_japanese")],
            [InlineKeyboardButton(text=get_text(user_id, "lang_korean"), callback_data="lang_korean")],
            [InlineKeyboardButton(text=get_text(user_id, "btn_back_main"), callback_data="menu_main")]
        ]
    )

def courses_keyboard(user_id: int, courses: list) -> InlineKeyboardMarkup:
    # Kurs nomlarini endi kalit orqali tarjima qilamiz
    buttons = [[InlineKeyboardButton(text=get_text(user_id, course), callback_data=f"course_{course}")] for course in courses]
    buttons.append([InlineKeyboardButton(text=get_text(user_id, "btn_back_main"), callback_data="menu_main")])
    return InlineKeyboardMarkup(inline_keyboard=buttons)

def certificate_subjects_keyboard(user_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text=get_text(user_id, "cert_math"), callback_data="cert_cert_math"),
             InlineKeyboardButton(text=get_text(user_id, "cert_physics"), callback_data="cert_cert_physics")],
            [InlineKeyboardButton(text=get_text(user_id, "cert_chemistry"), callback_data="cert_cert_chemistry"),
             InlineKeyboardButton(text=get_text(user_id, "cert_biology"), callback_data="cert_cert_biology")],
            [InlineKeyboardButton(text=get_text(user_id, "cert_history"), callback_data="cert_cert_history"),
             InlineKeyboardButton(text=get_text(user_id, "cert_informatics"), callback_data="cert_cert_informatics")],
            [InlineKeyboardButton(text=get_text(user_id, "btn_back_main"), callback_data="menu_main")]
        ]
    )
