from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    CallbackQueryHandler,
    MessageHandler,
    ContextTypes,
    filters
)
import requests
from config import BOT_TOKEN

# ===== Функции бота =====
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("Погода на завтра", callback_data='weather')]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    # Отправляем отдельное сообщение с кнопкой
    await update.message.reply_text(
        'Привет! Я твой бот. Кнопка ниже всегда активна.',
        reply_markup=reply_markup
    )

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == 'weather':
        url = (
            "https://api.open-meteo.com/v1/forecast?"
            "latitude=59.93&longitude=30.33&daily=temperature_2m_max,temperature_2m_min&timezone=Europe/Moscow"
        )
        resp = requests.get(url).json()
        tomorrow_temp_max = resp['daily']['temperature_2m_max'][1]
        tomorrow_temp_min = resp['daily']['temperature_2m_min'][1]

        # Отправляем отдельное сообщение с погодой
        await query.message.reply_text(
            text=f"Погода в СПб завтра:\nМаксимальная: {tomorrow_temp_max}°C\nМинимальная: {tomorrow_temp_min}°C"
        )

async def text_messages(update: Update, context: ContextTypes.DEFAULT_TYPE):
    msg = update.message.text.lower()
    if "как дела" in msg:
        await update.message.reply_text("Всё хорошо, я работаю!")

# ===== Создаём приложение бота =====
app = ApplicationBuilder().token(BOT_TOKEN).build()

# ===== Регистрируем обработчики =====
app.add_handler(CommandHandler("start", start))
app.add_handler(CallbackQueryHandler(button))
app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), text_messages))

# ===== Запуск бота =====
app.run_polling()
