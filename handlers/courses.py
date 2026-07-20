from aiogram import Router, F
from aiogram.types import CallbackQuery
from keyboards.inline import languages_keyboard, courses_keyboard, certificate_subjects_keyboard
from locales import get_text

router = Router()

# Chet tillari
@router.callback_query(F.data == "menu_languages")
async def languages_menu(callback: CallbackQuery):
    user_id = callback.from_user.id
    await callback.message.edit_text(get_text(user_id, "choose_lang_courses"), reply_markup=languages_keyboard(user_id))

# Milliy sertifikat
@router.callback_query(F.data == "menu_certificates")
async def certificate_menu(callback: CallbackQuery):
    user_id = callback.from_user.id
    await callback.message.edit_text(get_text(user_id, "choose_subject"), reply_markup=certificate_subjects_keyboard(user_id))

# Tillar bo'yicha kurslar
courses_data = {
    "lang_english": ["course_eng_beginner", "course_eng_ielts", "course_eng_cert", "course_eng_fast"],
    "lang_russian": ["course_rus_beginner", "course_rus_advanced", "course_rus_cert"],
    "lang_japanese": ["course_jap_beginner", "course_jap_advanced", "course_jap_jlpt", "course_jap_intensive"],
    "lang_korean": ["course_kor_beginner", "course_kor_advanced", "course_kor_topik", "course_kor_intensive"]
}

@router.callback_query(F.data.startswith("lang_"))
async def show_courses(callback: CallbackQuery):
    user_id = callback.from_user.id
    lang_key = callback.data
    courses = courses_data.get(lang_key, [])
    await callback.message.edit_text(get_text(user_id, "choose_course"), reply_markup=courses_keyboard(user_id, courses))
