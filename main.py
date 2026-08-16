import os
import asyncio
from http.server import HTTPServer, BaseHTTPRequestHandler
import threading
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# 1. Получаем токен из настроек окружения
TOKEN = os.getenv("8053676675:AAG-BA2tHYYvC2FD9WRT1wXUpsLT5QrPqII")

# 2. Обработка команды /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name or "друг"
    
    # Создаем кнопки под сообщением
    keyboard = [
        [
            InlineKeyboardButton("📂 Портфолио", callback_data="portfolio"),
            InlineKeyboardButton("📞 Контакты", callback_data="contacts")
        ]
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)

    await update.message.reply_text(
        f"👋 Привет, {user_name}!\n\nЯ бот-визитка progarma_bot.\nВыберите нужную опцию ниже:",
        reply_markup=reply_markup
    )

# 3. Обработка нажатий на кнопки
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()

    if query.data == "portfolio":
        await query.edit_message_text(
            "📂 **Мои работы:**\n\n• Web (HTML/CSS/JS)\n• 3D Моделирование (Blender)\n• Видеомонтаж",
            parse_mode="Markdown"
        )
    elif query.data == "contacts":
        await query.edit_message_text(
            "📞 **Связь со мной:**\n\nTelegram: @your_username",
            parse_mode="Markdown"
        )

# 4. Простой веб-сервер для порта Render (чтобы деплой не падал)
class SimpleHTTPRequestHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.end_headers()
        self.wfile.write(b"Bot is alive!")

def run_http_server():
    port = int(os.getenv("PORT", 10000))
    server = HTTPServer(("0.0.0.0", port), SimpleHTTPRequestHandler)
    server.serve_forever()

# 5. Запуск бота
if __name__ == "__main__":
    if not TOKEN:
        print("ОШИБКА: Задайте BOT_TOKEN в настройках Environment!")
        exit(1)

    # Запускаем HTTP-сервер в отдельном потоке
    threading.Thread(target=run_http_server, daemon=True).start()

    # Запускаем бота
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))

    print("Бот запущен...")
    app.run_polling()