import logging
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes
import os

# Настройка логирования
logging.basicConfig(format='%(asctime)s - %(name)s - %(levelname)s - %(message)s', level=logging.INFO)

# Токен берется из переменных окружения
TOKEN = os.environ.get('TELEGRAM_TOKEN', 'YOUR_TOKEN_HERE')
ADMIN_IDS = [123456789]  # 👈 ЗДЕСЬ ВСТАВЬ СВОЙ TELEGRAM ID

# Команда /start
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    keyboard = [
        [InlineKeyboardButton("📱 TG Аккаунты", callback_data='tg_accounts')],
        [InlineKeyboardButton("🎮 Игровые аккаунты", callback_data='game_accounts')],
        [InlineKeyboardButton("📈 Накрутка", callback_data='promo')]
    ]
    
    if update.effective_user.id in ADMIN_IDS:
        keyboard.append([InlineKeyboardButton("⚙️ Админ панель", callback_data='admin_panel')])
    
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text("👋 Добро пожаловать в MKSTORE!\n\nВыбери нужный раздел:", reply_markup=reply_markup)

# Обработчик кнопок
async def button_handler(update: Update, context: ContextTypes.DEFAULT_TYPE):
    query = update.callback_query
    await query.answer()
    
    if query.data == 'tg_accounts':
        text = "📱 *TG Аккаунты*\n\n1️⃣ Аккаунт 2025 - 150₽\n2️⃣ Аккаунт 2024 - 120₽\n3️⃣ Premium 2025 - 500₽\n\nНапиши @admin для покупки"
        await query.message.reply_text(text, parse_mode='Markdown')
    
    elif query.data == 'game_accounts':
        text = "🎮 *Игровые аккаунты*\n\n1️⃣ Steam - 300₽\n2️⃣ Minecraft - 250₽\n3️⃣ PUBG - 400₽\n\nНапиши @admin для покупки"
        await query.message.reply_text(text, parse_mode='Markdown')
    
    elif query.data == 'promo':
        text = "📈 *Накрутка*\n\n1️⃣ Подписчики - 10₽/100шт\n2️⃣ Просмотры - 5₽/1000шт\n\nНапиши @admin для заказа"
        await query.message.reply_text(text, parse_mode='Markdown')

def main():
    app = Application.builder().token(TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button_handler))
    print("🤖 Бот запущен...")
    app.run_polling()

if __name__ == '__main__':
    main()