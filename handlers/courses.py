from aiogram import Router, F
from aiogram.types import CallbackQuery
from aiogram.fsm.context import FSMContext
from keyboards.inline import category_keyboard, detail_keyboard
from locales import get_text, user_langs
from catalog import ALL, description, group

router = Router()

@router.callback_query(F.data.in_({'menu_languages', 'menu_certificates', 'menu_youth'}))
async def category_menu(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    category = {'menu_languages': 'languages', 'menu_certificates': 'national', 'menu_youth': 'youth'}[callback.data]
    await callback.answer()
    await callback.message.edit_text(get_text(callback.from_user.id, 'choose_subject'), reply_markup=category_keyboard(callback.from_user.id, category))

@router.callback_query(F.data.startswith('detail:'))
async def course_details(callback: CallbackQuery):
    course = callback.data.split(':', 1)[1]
    await callback.answer()
    if course not in ALL:
        return
    user = callback.from_user.id
    await callback.message.edit_text(description(course, user_langs.get(user, 'uz')), reply_markup=detail_keyboard(user, course, group(course)))

# Old keyboards cannot enrol into removed beginner or intensive courses.
@router.callback_query(F.data.startswith('lang_') | F.data.startswith('course_') | F.data.startswith('cert_'))
async def obsolete_course(callback: CallbackQuery):
    from keyboards.inline import main_menu_inline
    await callback.answer()
    await callback.message.edit_text(get_text(callback.from_user.id, 'main_menu'), reply_markup=main_menu_inline(callback.from_user.id))
