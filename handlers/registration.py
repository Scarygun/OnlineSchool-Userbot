from aiogram import Router, F
from aiogram.types import Message, CallbackQuery, ReplyKeyboardRemove
from aiogram.fsm.context import FSMContext
from states.form import RegistrationForm
from keyboards.reply import cancel_keyboard
from keyboards.inline import main_menu_inline
from locales import get_text, TEXTS

router = Router()

cancel_texts = [TEXTS["uz"]["btn_cancel"], TEXTS["ru"]["btn_cancel"], TEXTS["en"]["btn_cancel"]]

# Kurs yoki sertifikat tanlanganda arizani boshlash
@router.callback_query(F.data.startswith("course_"))
async def start_course_registration(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    course_key = callback.data.replace("course_", "")
    course_name = get_text(user_id, course_key)
    await state.update_data(course_name=course_name)
    await state.set_state(RegistrationForm.first_name)
    text = get_text(user_id, "reg_start", course=course_name)
    await callback.message.answer(text, reply_markup=cancel_keyboard(user_id))

@router.callback_query(F.data.startswith("cert_"))
async def start_cert_registration(callback: CallbackQuery, state: FSMContext):
    user_id = callback.from_user.id
    subject_key = callback.data.replace("cert_", "")
    course_name = get_text(user_id, subject_key) + get_text(user_id, "cert_postfix")
    await state.update_data(course_name=course_name)
    await state.set_state(RegistrationForm.first_name)
    text = get_text(user_id, "reg_start", course=course_name)
    await callback.message.answer(text, reply_markup=cancel_keyboard(user_id))

# Bekor qilish tugmasi
@router.message(F.text.in_(cancel_texts))
async def cancel_registration(message: Message, state: FSMContext):
    user_id = message.from_user.id
    current_state = await state.get_state()
    if current_state is None:
        return
    await state.clear()
    await message.answer(get_text(user_id, "reg_cancel"), reply_markup=ReplyKeyboardRemove())
    await message.answer(get_text(user_id, "main_menu"), reply_markup=main_menu_inline(user_id))

# Ism
@router.message(RegistrationForm.first_name)
async def process_first_name(message: Message, state: FSMContext):
    user_id = message.from_user.id
    if message.text in cancel_texts:
        return
    await state.update_data(first_name=message.text)
    await state.set_state(RegistrationForm.last_name)
    await message.answer(get_text(user_id, "reg_last_name"))

# Familiya
@router.message(RegistrationForm.last_name)
async def process_last_name(message: Message, state: FSMContext):
    user_id = message.from_user.id
    if message.text in cancel_texts:
        return
    await state.update_data(last_name=message.text)
    await state.set_state(RegistrationForm.phone)
    await message.answer(get_text(user_id, "reg_phone"))

# Telefon
@router.message(RegistrationForm.phone)
async def process_phone(message: Message, state: FSMContext):
    user_id = message.from_user.id
    if message.text in cancel_texts:
        return
    await state.update_data(phone=message.text)
    await state.set_state(RegistrationForm.age)
    await message.answer(get_text(user_id, "reg_age"))

# Yosh
@router.message(RegistrationForm.age)
async def process_age(message: Message, state: FSMContext):
    user_id = message.from_user.id
    if message.text in cancel_texts:
        return
    if not message.text.isdigit():
        await message.answer(get_text(user_id, "reg_age_error"))
        return
    
    await state.update_data(age=message.text)
    await state.set_state(RegistrationForm.telegram_username)
    await message.answer(get_text(user_id, "reg_username"), parse_mode="Markdown")

# Telegram username va adminga jo'natish
@router.message(RegistrationForm.telegram_username)
async def process_username(message: Message, state: FSMContext):
    user_id = message.from_user.id
    if message.text in cancel_texts:
        return
        
    await state.update_data(telegram_username=message.text)
    user_data = await state.get_data()
    
    # Adminga doim O'zbek tilida yuboramiz
    admin_text = (
        f"📄 Yangi ariza:\n\n"
        f"📚 Kurs: {user_data['course_name']}\n"
        f"👤 Ism: {user_data['first_name']}\n"
        f"👥 Familiya: {user_data['last_name']}\n"
        f"📱 Telefon: {user_data['phone']}\n"
        f"🎂 Yosh: {user_data['age']}\n"
        f"📝 Kiritilgan username: {user_data['telegram_username']}\n"
        f"🔗 Avtomatik olingan profil: @{message.from_user.username if message.from_user.username else 'mavjud emas'}"
    )
    
    from aiogram import Bot
    from config import ADMIN_BOT_TOKEN, ADMIN_CHAT_IDS
    
    try:
        if ADMIN_BOT_TOKEN:
            admin_bot = Bot(token=ADMIN_BOT_TOKEN)
            for chat_id in ADMIN_CHAT_IDS:
                try:
                    await admin_bot.send_message(chat_id=chat_id, text=admin_text)
                except Exception as e:
                    print(f"Xatolik (admin {chat_id}): {e}")
            await admin_bot.session.close()
        else:
            for chat_id in ADMIN_CHAT_IDS:
                try:
                    await message.bot.send_message(chat_id=chat_id, text=admin_text)
                except Exception as e:
                    print(f"Xatolik (admin {chat_id}): {e}")
            
        await message.answer(get_text(user_id, "reg_success"), reply_markup=ReplyKeyboardRemove())
        await message.answer(get_text(user_id, "main_menu"), reply_markup=main_menu_inline(user_id))
    except Exception as e:
        await message.answer(get_text(user_id, "reg_error", error=e), reply_markup=ReplyKeyboardRemove())
        await message.answer(get_text(user_id, "main_menu"), reply_markup=main_menu_inline(user_id))
    
    await state.clear()
