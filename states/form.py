from aiogram.fsm.state import State, StatesGroup

class RegistrationForm(StatesGroup):
    consent = State()
    first_name = State()
    phone = State()
    sending = State()
