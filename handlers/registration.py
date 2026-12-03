import re
import logging
from aiogram import Router, F, Bot
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.fsm.context import FSMContext
from states.form import RegistrationForm
from keyboards.reply import cancel_keyboard
from keyboards.inline import main_menu_inline
from locales import get_text, TEXTS
from catalog import ALL, name, price

router = Router()
cancel_texts = [TEXTS[code]['btn_cancel'] for code in ['uz', 'ru', 'en']]


def normalize_phone(value):
    digits = re.sub(r'\D', '', value or '')
    if len(digits) == 9:
        digits = '998' + digits
    return '+' + digits if re.fullmatch(r'998\d{9}', digits) else None


@router.callback_query(F.data.startswith('apply:'))
async def start_registration(callback: CallbackQuery, state: FSMContext):
    course = callback.data.split(':', 1)[1]
    await callback.answer()
    if course not in ALL:
        return
    await state.clear()
    await state.update_data(course=course)
    await state.set_state(RegistrationForm.consent)
    user = callback.from_user.id
    await callback.message.answer(get_text(user, 'reg_consent'), reply_markup=InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text=get_text(user, 'btn_consent'), callback_data='registration_consent')],
        [InlineKeyboardButton(text=get_text(user, 'btn_back_main'), callback_data='menu_main')]]))


@router.callback_query(RegistrationForm.consent, F.data == 'registration_consent')
async def consent(callback: CallbackQuery, state: FSMContext):
    await callback.answer()
    user = callback.from_user.id
    data = await state.get_data()
    await state.update_data(consent=True)
    await state.set_state(RegistrationForm.first_name)
    await callback.message.answer(get_text(user, 'reg_start', course=name(data['course'])), reply_markup=cancel_keyboard(user))


@router.message(F.text.in_(cancel_texts))
async def cancel_registration(message: Message, state: FSMContext):
    await state.clear()
    user = message.from_user.id
    await message.answer(get_text(user, 'reg_cancel'), reply_markup=ReplyKeyboardRemove())
    await message.answer(get_text(user, 'main_menu'), reply_markup=main_menu_inline(user))


@router.message(RegistrationForm.first_name)
async def first_name(message: Message, state: FSMContext):
    user = message.from_user.id
    text = (message.text or '').strip()
    if not text or len(text) > 100 or text.startswith('/'):
        await message.answer(get_text(user, 'reg_name_error'))
        return
    await state.update_data(first_name=text)
    await state.set_state(RegistrationForm.phone)
    await message.answer(get_text(user, 'reg_phone'))


@router.message(RegistrationForm.phone)
async def phone(message: Message, state: FSMContext):
    user = message.from_user.id
    number = normalize_phone(message.text)
    if not number:
        await message.answer(get_text(user, 'reg_phone_error'))
        return
    data = await state.get_data()
    if not data.get('consent') or data.get('course') not in ALL:
        await state.clear()
        return
    await state.set_state(RegistrationForm.sending)
    course = data['course']
    text = (f"Yangi ariza — Online School (bot)\nIsm: {data['first_name']}\nTelefon: {number}\n"
            f"Kurs: {name(course)}\nNarx: {price(course)}\n"
            f"Telegram: {'@' + message.from_user.username if message.from_user.username else 'Mavjud emas'}\n"
            f"Telegram ID: {user}\nRozilik: berilgan")
    from config import ADMIN_BOT_TOKEN, ADMIN_CHAT_IDS
    bot = Bot(token=ADMIN_BOT_TOKEN) if ADMIN_BOT_TOKEN else message.bot
    delivered = 0
    try:
        for chat in ADMIN_CHAT_IDS:
            try:
                await bot.send_message(chat_id=chat, text=text)
                delivered += 1
            except Exception:
                logging.warning('Ariza administrator chatiga yetkazilmadi.')
    finally:
        if ADMIN_BOT_TOKEN:
            await bot.session.close()
    if not delivered:
        await state.set_state(RegistrationForm.phone)
        await message.answer(get_text(user, 'reg_error'))
        return
    await state.clear()
    await message.answer(get_text(user, 'reg_success'), reply_markup=ReplyKeyboardRemove())
    await message.answer(get_text(user, 'main_menu'), reply_markup=main_menu_inline(user))
