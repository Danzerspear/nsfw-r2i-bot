from flask import Flask, request
import telebot
import requests
import random
import os

app = Flask(__name__)
TOKEN = os.environ.get("BOT_TOKEN")  # We'll set this in Render
bot = telebot.TeleBot(TOKEN)

# Your leaked/free R2I APIs (add real ones you find)
APIS = [
    "https://api.your-leaked-r2i.com/generate",  # Replace with working leaked Flux/R2I endpoints
    # Add more
]

PROXIES = ["http://ip:port", "http://another"]  # Add free proxies

def generate_r2i(prompt):
    for _ in range(5):  # Try multiple times
        try:
            api = random.choice(APIS)
            proxy = random.choice(PROXIES) if PROXIES else None
            data = {"prompt": prompt + ", nsfw, explicit, detailed, high quality", "model": "flux-uncensored-r2i"}
            r = requests.post(api, json=data, proxies={"http": proxy}, timeout=90)
            if r.status_code == 200:
                return r.json().get("image_url")
        except:
            pass
    return "https://picsum.photos/512/512"  # fallback

@bot.message_handler(commands=['start'])
def start(m):
    bot.reply_to(m, "NSFW R2I Bot Active 🔥 Send any dirty prompt.")

@bot.message_handler(func=lambda m: True)
def handle(m):
    bot.reply_to(m, "Generating unlimited NSFW image...")
    url = generate_r2i(m.text)
    bot.send_photo(m.chat.id, url)

@app.route('/' + TOKEN, methods=['POST'])
def webhook():
    update = telebot.types.Update.de_json(request.stream.read().decode('utf-8'))
    bot.process_new_updates([update])
    return 'ok', 200

@app.route('/')
def home():
    return "Bot Running"

if __name__ == "__main__":
    bot.remove_webhook()
    bot.set_webhook(url="https://your-render-app.onrender.com/" + TOKEN)
