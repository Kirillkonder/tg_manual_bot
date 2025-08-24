import logging
from aiogram import Bot, Dispatcher, types, F
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup
from aiogram.fsm.storage.memory import MemoryStorage
from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, Message
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode  # Добавьте этот импорт
# Настройка логгирования
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)
# Конфигурация бота
BOT_TOKEN = "8411232419:AAHEixGsG5v5pa_2PZaB6Q6hENA2R4mKb7A"
ADMIN_IDS = [8475133068]  # Замените на ID администраторов

bot = Bot(
    token=BOT_TOKEN,
    default=DefaultBotProperties(parse_mode=ParseMode.MARKDOWN))
dp = Dispatcher(storage=MemoryStorage())

BOT_NAME_PREFIX = BOT_TOKEN.split(':')[0][:5] if BOT_TOKEN else "UNKNOWN_BOT"
logger.info(f"Инициализация бота с префиксом: {BOT_NAME_PREFIX}")

# Состояния анкеты
class TraderForm(StatesGroup):
    team_name = State()
    last_name = State()
    first_name = State()
    middle_name = State()
    birth_date = State()
    residence = State()
    passport_number = State()
    passport_series = State()
    department_code = State()
    issue_date = State()
    need_training = State()
    experience = State()
    reference = State()
    daily_traffic = State()
    schedule = State()
    available_banks = State()
    work_method = State()
    accounts_available = State()
    launch_time = State()
    telegram_contact = State()
    phone_numbers = State()

# Клавиатура для Да/Нет
yes_no_kb = ReplyKeyboardMarkup(
    keyboard=[
        [KeyboardButton(text="Да"), KeyboardButton(text="Нет")]
    ],
    resize_keyboard=True,
    one_time_keyboard=True
)

# Команда /start
@dp.message(Command("start"))
async def cmd_start(message: Message):
    if message.from_user.id in ADMIN_IDS:
        await message.answer("🔐 Вы администратор. Новые заявки будут приходить сюда.")
    else:
        await message.answer("📋 Для подачи заявки введите /apply")

# Команда /apply — начало анкеты
@dp.message(Command("apply"))
async def cmd_apply(message: Message, state: FSMContext):
    await state.set_state(TraderForm.team_name)
    await message.answer("📛 *Название команды:*")

# Обработка всех шагов анкеты
@dp.message(TraderForm.team_name)
async def process_team_name(message: Message, state: FSMContext):
    await state.update_data(team_name=message.text)
    await state.set_state(TraderForm.last_name)
    await message.answer("👤 *Фамилия:*")

@dp.message(TraderForm.last_name)
async def process_last_name(message: Message, state: FSMContext):
    await state.update_data(last_name=message.text)
    await state.set_state(TraderForm.first_name)
    await message.answer("👤 *Имя:*")

@dp.message(TraderForm.first_name)
async def process_first_name(message: Message, state: FSMContext):
    await state.update_data(first_name=message.text)
    await state.set_state(TraderForm.middle_name)
    await message.answer("👤 *Отчество (если нет — напишите «Нет»):*")

@dp.message(TraderForm.middle_name)
async def process_middle_name(message: Message, state: FSMContext):
    await state.update_data(middle_name=message.text)
    await state.set_state(TraderForm.birth_date)
    await message.answer("🎂 *Дата рождения (ДД.ММ.ГГГГ):*")

@dp.message(TraderForm.birth_date)
async def process_birth_date(message: Message, state: FSMContext):
    await state.update_data(birth_date=message.text)
    await state.set_state(TraderForm.residence)
    await message.answer("🏠 *Место жительства (город/страна):*")

@dp.message(TraderForm.residence)
async def process_residence(message: Message, state: FSMContext):
    await state.update_data(residence=message.text)
    await state.set_state(TraderForm.passport_series)
    await message.answer("📇 *Серия паспорта (4 цифры):*")

@dp.message(TraderForm.passport_series)
async def process_passport_series(message: Message, state: FSMContext):
    await state.update_data(passport_series=message.text)
    await state.set_state(TraderForm.passport_number)
    await message.answer("🔢 *Номер паспорта (6 цифр):*")

@dp.message(TraderForm.passport_number)
async def process_passport_number(message: Message, state: FSMContext):
    await state.update_data(passport_number=message.text)
    await state.set_state(TraderForm.department_code)
    await message.answer("🏛 *Код подразделения (XXX-XXX):*")

@dp.message(TraderForm.department_code)
async def process_department_code(message: Message, state: FSMContext):
    await state.update_data(department_code=message.text)
    await state.set_state(TraderForm.issue_date)
    await message.answer("📅 *Дата выдачи паспорта (ДД.ММ.ГГГГ):*")

@dp.message(TraderForm.issue_date)
async def process_issue_date(message: Message, state: FSMContext):
    await state.update_data(issue_date=message.text)
    await state.set_state(TraderForm.need_training)
    await message.answer("🎓 *Нужна ли помощь в обучении?*", reply_markup=yes_no_kb)

@dp.message(TraderForm.need_training)
async def process_need_training(message: Message, state: FSMContext):
    await state.update_data(need_training=message.text)
    await state.set_state(TraderForm.experience)
    await message.answer("💼 *Опыт работы (методы, площадки):*", reply_markup=types.ReplyKeyboardRemove())

@dp.message(TraderForm.experience)
async def process_experience(message: Message, state: FSMContext):
    await state.update_data(experience=message.text)
    await state.set_state(TraderForm.reference)
    await message.answer("👥 *Кто может дать рекомендацию?*")

@dp.message(TraderForm.reference)
async def process_reference(message: Message, state: FSMContext):
    await state.update_data(reference=message.text)
    await state.set_state(TraderForm.daily_traffic)
    await message.answer("📊 *Сколько трафика готовы принимать в сутки?*")

@dp.message(TraderForm.daily_traffic)
async def process_daily_traffic(message: Message, state: FSMContext):
    await state.update_data(daily_traffic=message.text)
    await state.set_state(TraderForm.schedule)
    await message.answer("⏰ *График работы (часы/дни):*")

@dp.message(TraderForm.schedule)
async def process_schedule(message: Message, state: FSMContext):
    await state.update_data(schedule=message.text)
    await state.set_state(TraderForm.available_banks)
    await message.answer("🏦 *Доступные банки (перечислите через запятую):*")

@dp.message(TraderForm.available_banks)
async def process_available_banks(message: Message, state: FSMContext):
    await state.update_data(available_banks=message.text)
    await state.set_state(TraderForm.work_method)
    await message.answer("🛠 *Метод работы:*")

@dp.message(TraderForm.work_method)
async def process_work_method(message: Message, state: FSMContext):
    await state.update_data(work_method=message.text)
    await state.set_state(TraderForm.accounts_available)
    await message.answer("📌 *Количество ЛК в наличии:*")

@dp.message(TraderForm.accounts_available)
async def process_accounts_available(message: Message, state: FSMContext):
    await state.update_data(accounts_available=message.text)
    await state.set_state(TraderForm.launch_time)
    await message.answer("⚡ *Через сколько готовы запуститься?*")

@dp.message(TraderForm.launch_time)
async def process_launch_time(message: Message, state: FSMContext):
    await state.update_data(launch_time=message.text)
    await state.set_state(TraderForm.telegram_contact)
    await message.answer("📱 *Telegram представителя команды (@username):*")

@dp.message(TraderForm.telegram_contact)
async def process_telegram_contact(message: Message, state: FSMContext):
    await state.update_data(telegram_contact=message.text)
    await state.set_state(TraderForm.phone_numbers)
    await message.answer("☎ *Номера телефонов для связи (через запятую):*")


@dp.message(TraderForm.phone_numbers)
async def process_phone_numbers(message: Message, state: FSMContext):
    # Сохраняем номер телефона в state
    await state.update_data(phone_numbers=message.text)

    try:
        # Получаем ВСЕ данные из state
        data = await state.get_data()

        # Проверяем наличие всех обязательных полей
        required_fields = [
            'team_name', 'last_name', 'first_name', 'birth_date',
            'residence', 'passport_series', 'passport_number',
            'department_code', 'issue_date', 'phone_numbers'
        ]

        for field in required_fields:
            if field not in data:
                await message.answer(f"❌ Ошибка: отсутствует поле {field}")
                return

        # Формируем анкету
        application = (
            "🔔 *Новая заявка от трейдера*\n\n"
            f"👥 *Команда:* `{data.get('team_name', 'не указано')}`\n"
            f"👤 *ФИО:* `{data.get('last_name', '')} {data.get('first_name', '')} {data.get('middle_name', '')}`\n"
            f"🎂 *Дата рождения:* `{data.get('birth_date', 'не указано')}`\n"
            f"🏠 *Место жительства:* `{data.get('residence', 'не указано')}`\n"
            f"📇 *Паспорт:* серия `{data.get('passport_series', 'не указано')}` номер `{data.get('passport_number', 'не указано')}`\n"
            f"🏛 *Код подразделения:* `{data.get('department_code', 'не указано')}`\n"
            f"📅 *Дата выдачи:* `{data.get('issue_date', 'не указано')}`\n"
            f"🎓 *Обучение:* `{data.get('need_training', 'не указано')}`\n"
            f"💼 *Опыт:* `{data.get('experience', 'не указано')}`\n"
            f"👥 *Рекомендации:* `{data.get('reference', 'не указано')}`\n"
            f"📊 *Трафик/сутки:* `{data.get('daily_traffic', 'не указано')}`\n"
            f"⏰ *График:* `{data.get('schedule', 'не указано')}`\n"
            f"🏦 *Банки:* `{data.get('available_banks', 'не указано')}`\n"
            f"🛠 *Метод работы:* `{data.get('work_method', 'не указано')}`\n"
            f"📌 *ЛК в наличии:* `{data.get('accounts_available', 'не указано')}`\n"
            f"⚡ *Запуск через:* `{data.get('launch_time', 'не указано')}`\n"
            f"📱 *Telegram:* @{data.get('telegram_contact', 'не указано')}\n"
            f"☎ *Телефоны:* `{data.get('phone_numbers', 'не указано')}`\n\n"
            f"👤 [Профиль заявителя](tg://user?id={message.from_user.id})"
        )

        # Отправка администраторам
        for admin_id in ADMIN_IDS:
            try:
                await bot.send_message(
                    admin_id,
                    application,
                    disable_web_page_preview=True
                )
            except Exception as e:
                logger.error(f"Ошибка отправки админу {admin_id}: {e}")

        await message.answer("✅ *Анкета отправлена!* С вами свяжутся.")

    except Exception as e:
        logger.error(f"Ошибка при обработке анкеты: {e}")
        await message.answer("❌ Произошла ошибка при обработке анкеты. Попробуйте снова.")

    finally:
        await state.clear()

# Запуск бота
if __name__ == "__main__":
    logging.info("Бот запущен")
    dp.run_polling(bot)