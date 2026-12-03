from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from locales import get_text, user_langs
from catalog import SUBJECTS, LANGUAGES, YOUTH, name


def button(text, data):
    return InlineKeyboardButton(text=text, callback_data=data)


def bot_language_keyboard():
    return InlineKeyboardMarkup(inline_keyboard=[[button(label, 'setlang_' + code)] for code, label in [('uz', "🇺🇿 O‘zbek tili"), ('ru', '🇷🇺 Русский'), ('en', '🇬🇧 English')]])


def main_menu_inline(user_id):
    return InlineKeyboardMarkup(inline_keyboard=[
        [button(get_text(user_id, 'btn_cert'), 'menu_certificates')],
        [button(get_text(user_id, 'btn_courses'), 'menu_languages')],
        [button(get_text(user_id, 'btn_youth'), 'menu_youth')],
        [button(get_text(user_id, 'btn_faq'), 'menu_faq'), button(get_text(user_id, 'btn_contact'), 'menu_contact')],
        [button(get_text(user_id, 'btn_lang'), 'menu_change_lang')]])


def category_keyboard(user_id, category):
    items = {'national': SUBJECTS, 'languages': LANGUAGES, 'youth': YOUTH}[category]
    lang = user_langs.get(user_id, 'uz')
    return InlineKeyboardMarkup(inline_keyboard=[[button(name(course, lang), 'detail:' + course)] for course in items] + [[button(get_text(user_id, 'btn_back_main'), 'menu_main')]])


def detail_keyboard(user_id, course, category):
    return InlineKeyboardMarkup(inline_keyboard=[
        [button(get_text(user_id, 'btn_apply'), 'apply:' + course)],
        [button(get_text(user_id, 'btn_back_faq'), {'national': 'menu_certificates', 'languages': 'menu_languages', 'youth': 'menu_youth'}[category])],
        [button(get_text(user_id, 'btn_back_main'), 'menu_main')]])


def faq_inline(user_id):
    return InlineKeyboardMarkup(inline_keyboard=[[button(get_text(user_id, f'faq_q{i}'), f'faq_{i}')] for i in range(1, 9)] + [[button(get_text(user_id, 'btn_back_main'), 'menu_main')]])
