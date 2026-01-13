import telebot
import requests
import base64
import os

BOT_TOKEN = os.environ["BOT_TOKEN"]
GEMINI_KEY = os.environ["GEMINI_KEY"]

bot = telebot.TeleBot(BOT_TOKEN)

@bot.message_handler(commands=["start"])
def start(msg):
    bot.send_message(msg.chat.id, "Отправь фото — я обработаю его через Nano Banana 🍌")

@bot.message_handler(content_types=["photo"])
def handle_photo(msg):
    file_info = bot.get_file(msg.photo[-1].file_id)
    img = bot.download_file(file_info.file_path)

    b64 = base64.b64encode(img).decode()

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash-image:generateContent?key={GEMINI_KEY}"

    payload = {
        "contents": [{
            "parts": [
                {"text": "Enhance this image in cinematic high quality"},
                {
                    "inline_data": {
                        "mime_type": "image/jpeg",
                        "data": b64
                    }
                }
            ]
        }]
    }

    r = requests.post(url, json=payload).json()

    try:
        out = r["candidates"][0]["content"]["parts"][0]["inline_data"]["data"]
        bot.send_photo(msg.chat.id, base64.b64decode(out))
    except:
        bot.send_message(msg.chat.id, "Ошибка Nano Banana")

bot.infinity_polling()
