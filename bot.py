import os
import httpx
from telegram import Update
from telegram.ext import Application, CommandHandler, MessageHandler, filters, ContextTypes
ALLOWED_USER_ID = 441981732 # <- Мой ID в Telegram

# ⚠️ НИКОГДА не пиши токен прямо в код!
# Читаем из переменной окружения:
TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN")
API_URL = "https://Alhoren.pythonanywhere.com"

if not TOKEN:
    raise RuntimeError("Не задана переменная окружения TELEGRAM_BOT_TOKEN")

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(
        "Привет! Я бот-сортировщик.\n\n"
        "Команды:\n"
        "/sort <путь> — рассортировать папку\n"
        "Пример: /sort C:\\Users\\Alhor\\Downloads\\TestSort"
    )

async def sort_command(update: Update, context: ContextTypes.DEFAULT_TYPE):
    """Обработчик команды /sort"""
    # 🔒 Проверка прав доступа
    if update.effective_user.id != ALLOWED_USER_ID:
        await update.message.reply_text("⛔ У вас нет прав на эту команду.")
        return
    
    # Проверяем, что пользователь передал путь
    if not context.args:
        await update.message.reply_text(
            "❌ Ошибка: не указан путь к папке.\n\n"
            "Использование: /sort C:\\путь\\к\\папке"
        )
        return
    
    # Собираем путь из аргументов (может содержать пробелы)
    folder_path = " ".join(context.args)

    # Отправляем сообщение "работаю..."
    status_msg = await update.message.reply_text(f"⏳ Сортирую папку: {folder_path}")

    # Делаем HTTP-запрос к FastAPI
    try:
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{API_URL}/sort",
                json={"path": folder_path},
                timeout=60.0
            )
        if response.status_code == 200:
            result = response.json()
            await status_msg.edit_text(f"✅ {result['message']}")
        else:
            await status_msg.edit_text(f"❌ Ошибка API: {response.text}")
    except Exception as e:
        await status_msg.edit_text(f"❌ Ошибка соединения с сервером: {e}")

async def echo(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text(f"Ты написал: {update.message.text}")

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("sort", sort_command))  # ← ЭТА СТРОКА БЫЛА ПРОПУЩЕНА!
    app.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, echo))
    print("🤖 Бот запущен! Нажми Ctrl+C для остановки.")
    app.run_polling()

if __name__ == "__main__":
    main()