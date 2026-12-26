from vkbottle.bot import Bot, Message
from vkbottle import Keyboard, KeyboardButtonColor, Text

# Вставь сюда токен своего сообщества ВК
bot = Bot(token="vk1.a.stHkaYd2yFpIMYNKrdL2wgAo_tVJlt1ueuPWWlSLXphAj2i0Hey2nYGaE1QC5stT65mnDFDfYHCKBeu-SZ8iWRFtyD6ehyGmbj5ZGDOrv5uxhlqSVg4niOtraEHDEa3GRahFRJiHp8IMOqJrkI0lwnnZIQ6zbLBiILKiosk8B0b5VEbHaOGTHzpFzHAyUdBK5jrf8nJLIEwKakHWPgCR0A")


# --- СОЗДАНИЕ КЛАВИАТУРЫ (МЕНЮ) ---
def get_main_keyboard():
    keyboard = Keyboard(one_time=False, inline=False)

    # 1 ряд кнопок
    keyboard.add(Text("👩‍💻 Обо мне"), color=KeyboardButtonColor.PRIMARY)
    keyboard.add(Text("💰 Услуги и цены"), color=KeyboardButtonColor.POSITIVE)
    keyboard.row()

    # 2 ряд кнопок
    keyboard.add(Text("💼 Портфолио"), color=KeyboardButtonColor.SECONDARY)
    keyboard.add(Text("⚙️ Технический стек"), color=KeyboardButtonColor.SECONDARY)
    keyboard.row()

    # 3 ряд кнопок
    keyboard.add(Text("🎥 Видео и отзывы"), color=KeyboardButtonColor.SECONDARY)
    keyboard.add(Text("📋 Условия работы"), color=KeyboardButtonColor.SECONDARY)
    keyboard.row()

    # 4 ряд кнопок
    keyboard.add(Text("📲 Контакты / Заказать"), color=KeyboardButtonColor.PRIMARY)

    return keyboard.get_json()


# --- ОБРАБОТЧИКИ СООБЩЕНИЙ ---

# Приветствие и вызов меню
@bot.on.message(text=["Начать", "начать", "Привет", "привет", "Меню", "меню"])
async def start_handler(message: Message):
    users_info = await bot.api.users.get(message.from_id)
    user_name = users_info[0].first_name

    text = (
        f"Привет, {user_name}! 👋\n\n"
        "Я бот-визитка разработчика умных чат-ботов и ИИ-ассистентов.\n"
        "Выбери нужный раздел на клавиатуре ниже, чтобы узнать подробности 👇"
    )
    await message.answer(text, keyboard=get_main_keyboard())


# Раздел: Обо мне
@bot.on.message(text="👩‍💻 Обо мне")
async def about_handler(message: Message):
    text = (
        "👩‍💻 **ОБО МНЕ**\n\n"
        "Меня зовут Милана. Я разработчик ботов для бизнеса.\n\n"
        "Делаю умных ботов для Telegram и VK с интеграцией ИИ (YandexGPT).\n"
        "Автоматизирую запись клиентов,оплату и отвы на вопросы.\n\n"
        "Работаю официально (самозанятая).Оплата 50\50, 14 дней поддержки.\n"
        "Связь:@mopsikkis"
    )
    await message.answer(text, keyboard=get_main_keyboard())


# Раздел: Услуги и цены
@bot.on.message(text="💰 Услуги и цены")
async def services_handler(message: Message):
    text = (
        "💰 **УСЛУГИ И ЦЕНЫ**\n\n"
        "Бот визитка(меню, услуги, контакты)-от 1 500 руб\n"
        "Бот с записью и напоминаниями - от 8 000 руб\n"
        "Бот с ИИ (YandexGPT, ответы на вопросы) - от 15 000 руб\n"
        "Сайт-визитка( адаптация шаблона) - от 8 000 руб\n"
        "Комплекс <сайт + бот> - от 20 000 руб\n\n"
        "Цена зависет от сложности. Напишите мне, и я скажу точнее!\n"
        "Связь:@mopsikkis"

    )
    await message.answer(text, keyboard=get_main_keyboard())


# Раздел: Портфолио
@bot.on.message(text="💼 Портфолио")
async def portfolio_handler(message: Message):
    text = (
        "💼 **МОИ КЕЙСЫ И ПОРТФОЛИО**\n\n"
        "🏥 **Бот для медицинской клиники с ИИ**\n"
        "• Умная запись на приём.\n"
        "• Отвечает на тревожные вопросы пациентов.\n"
        "• Ведёт по шагам и презентует услуги клиники.\n\n"
        "💇‍♀️ **Бот для парикмахерской**\n"
        "• Удобное интерактивное меню.\n"
        "• Онлайн-запись к мастерам.\n"
        "• Информация о часах работы и услугах."
    )
    await message.answer(text, keyboard=get_main_keyboard())


# Раздел: Технический стек
@bot.on.message(text="⚙️ Технический стек")
async def stack_handler(message: Message):
    text = (
        "⚙️ **ТЕХНИЧЕСКИЙ СТЕК И КАЧЕСТВО**\n\n"
        "• **Язык и фреймворк:** Python, Aiogram 3.x\n"
        "• **Развёртывание:** Docker, Linux VPS\n"
        "• **Надёжность:** чистый, поддерживаемый код\n"
        "• **Безопасность:** надёжное шифрование данных\n"
    )
    await message.answer(text, keyboard=get_main_keyboard())


# Раздел: Видео и отзывы
@bot.on.message(text="🎥 Видео и отзывы")
async def reviews_handler(message: Message):
    text = (
        "🎥 **ВИДЕО-ДЕМОНСТРАЦИЯ И ОТЗЫВЫ**\n\n"
        "Посмотреть, как мои боты работают вживую, а также почитать отзывы клиентов можно в моём канале:\n"
        "👉 Контакт: @mopsikkis\n"
        "Портфолио:t.me/+sNd2r6-WTJ82ODNi"
    )
    await message.answer(text, keyboard=get_main_keyboard())


# Раздел: Условия работы
@bot.on.message(text="📋 Условия работы")
async def terms_handler(message: Message):
    text = (
        "📋 **УСЛОВИЯ РАБОТЫ**\n\n"
        "💳 **Оплата 50/50:** 50% предоплата перед стартом, остальное — после тестирования готового бота.\n"
        "🛠 **Гарантия:** 14 дней бесплатной поддержки после запуска.\n"
        "🚀 **Сдача под ключ:** помогаю всё настроить, установить на сервер и запустить."
    )
    await message.answer(text, keyboard=get_main_keyboard())


# Раздел: Контакты
@bot.on.message(text="📲 Контакты / Заказать")
async def contacts_handler(message: Message):
    text = (
        "📲 **КОНТАКТЫ**\n\n"
        "Готова обсудить ваш проект и ответить на вопросы!\n\n"
        "✈️ **Telegram для связи:** @mopsikkis\n"
        "📢 **Канал с портфолио:** t.me/+sNd2r6-WTJ82ODNi"
    )
    await message.answer(text, keyboard=get_main_keyboard())


# Реакция на любой непонятный текст
@bot.on.message()
async def unknown_handler(message: Message):
    await message.answer(
        "Не совсем понял тебя 😅 Пожалуйста, используй кнопки меню ниже 👇",
        keyboard=get_main_keyboard()
    )


if __name__ == "__main__":
    print("Бот-визитка успешно запущен!")
    bot.run_forever()
