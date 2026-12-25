import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(message):
    bot.send_message(
        message.chat.id,
        "🚀 Добро пожаловать в CryioPP!\n\n"
        "Автоматический криптообмен.\n\n"
        "Выберите действие:",
        reply_markup=main_menu()
    )

def main_menu():
    markup = telebot.types.ReplyKeyboardMarkup(
        resize_keyboard=True
    )
    markup.add("💱 Обмен", "📊 Курсы")
    markup.add("👤 Профиль", "🆘 Поддержка")
    return markup

bot.infinity_polling()
