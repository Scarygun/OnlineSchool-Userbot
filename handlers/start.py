from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext
from aiogram.filters import CommandStart, Command
from keyboards.inline import bot_language_keyboard, main_menu_inline
from locales import user_langs, get_text

router = Router()

@router.message(CommandStart())
async def cmd_start(message: Message, state: FSMContext):
    await state.clear()
    user_id = message.from_user.id
    welcome_text = get_text(user_id, "welcome", name=message.from_user.full_name)
    await message.answer(welcome_text, reply_markup=ReplyKeyboardRemove())
    
    prompt_text = (
        "Iltimos, tilni tanlang:\n"
        "Пожалуйста, выберите язык:\n"
        "Please choose a language:"
    )
    await message.answer(prompt_text, reply_markup=bot_language_keyboard())

@router.callback_query(F.data.startswith("setlang_"))
async def set_language(callback: CallbackQuery):
    await callback.answer()
    lang_code = callback.data.split("_")[1]
    if lang_code not in {"uz", "ru", "en"}:
        return
    user_id = callback.from_user.id
    user_langs[user_id] = lang_code
    
    text = get_text(user_id, "main_menu")
    await callback.message.edit_text(text, reply_markup=main_menu_inline(user_id))

@router.callback_query(F.data == "menu_main")
async def back_to_main(callback: CallbackQuery, state: FSMContext):
    await state.clear()
    await callback.answer()
    user_id = callback.from_user.id
    await callback.message.edit_text(get_text(user_id, "main_menu"), reply_markup=main_menu_inline(user_id))

@router.callback_query(F.data == "menu_change_lang")
async def change_language(callback: CallbackQuery):
    await callback.answer()
    prompt_text = (
        "Iltimos, tilni tanlang:\n"
        "Пожалуйста, выберите язык:\n"
        "Please choose a language:"
    )
    await callback.message.edit_text(prompt_text, reply_markup=bot_language_keyboard())

@router.message(Command("help"))
async def cmd_help(message: Message):
    user_id = message.from_user.id
    text = get_text(user_id, "main_menu")
    await message.answer(text, reply_markup=main_menu_inline(user_id))
