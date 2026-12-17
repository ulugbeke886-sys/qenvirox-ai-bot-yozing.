
import os
import telebot

TOKEN = os.getenv("BOT_TOKEN")

if not TOKEN:
    raise ValueError("BOT_TOKEN sozlanmagan!")

bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def start(message):
    bot.reply_to(
        message,
        "🤖 QENVIROX AI STUDIO ga xush kelibsiz!\n\n"
        "🎬 AI Video\n"
        "🎵 AI Musiqa\n"
        "🖼 AI Rasm\n"
        "🎨 Multfilm va animatsiya\n"
        "🎥 Kino studiya\n\n"
        "Tez orada barcha xizmatlar ishga tushadi!"
    )

@bot.message_handler(func=lambda message: True)
def reply(message):
    bot.reply_to(message, "QENVIROX AI STUDIO xizmatiga xush kelibsiz!")

print("QENVIROX AI BOT ishga tushdi!")
bot.infinity_polling()
