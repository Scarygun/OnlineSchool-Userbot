from aiogram import Router, F
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from keyboards.inline import faq_inline, main_menu_inline
from locales import get_text

router = Router()

@router.callback_query(F.data == "menu_faq")
async def faq_menu(callback: CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id
    await callback.message.edit_text(get_text(user_id, "faq_prompt"), reply_markup=faq_inline(user_id))

@router.callback_query(F.data == "menu_contact")
async def contact_info(callback: CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id
    text = get_text(user_id, "contact_info")
    back_kb = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=get_text(user_id, "btn_back_main"), callback_data="menu_main")]])
    await callback.message.edit_text(text, reply_markup=back_kb)

@router.callback_query(F.data.startswith("faq_"))
async def faq_answers(callback: CallbackQuery):
    await callback.answer()
    user_id = callback.from_user.id
    faq_id = callback.data.replace("faq_", "")
    
    text = get_text(user_id, f"faq_a{faq_id}")
    if text == f"faq_a{faq_id}":  # Agar tarjima topilmasa (kalitning o'zi qaytsa)
        text = get_text(user_id, "faq_no_answer")
        
    back_kb = InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text=get_text(user_id, "btn_back_faq"), callback_data="menu_faq")]])
    await callback.message.edit_text(text, reply_markup=back_kb)
