import os
import telebot
from ai import real_ai
from db import log

TOKEN = os.getenv("BOT_TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=['start'])
def start(m):
    bot.send_message(m.chat.id, "🤖 PRO+ AI Bot فعال است\n\n/ai متن → تولید متن هوشمند")

@bot.message_handler(commands=['ai'])
def ai(m):
    try:
        prompt = m.text.replace("/ai", "").strip()

        if not prompt:
            bot.reply_to(m, "مثال:\n/ai یک متن گزارش درباره اسپم")
            return

        log(m.from_user.id, prompt)

        result = real_ai(prompt)

        bot.send_message(m.chat.id, f"🧠 AI Result:\n\n{result}")

    except:
        bot.reply_to(m, "خطا رخ داد")

print("AI Bot running...")
bot.infinity_polling()