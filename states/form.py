from aiogram.fsm.state import State, StatesGroup

class RegistrationForm(StatesGroup):
    course_name = State()
    first_name = State()
    last_name = State()
    phone = State()
    age = State()
    telegram_username = State()
