import time
import requests
from bs4 import BeautifulSoup
from telegram import Bot
import os

BOT_TOKEN = os.getenv("8817915291")
CHAT_ID = os.getenv("153800544")

URL = "https://www.bseindia.com/corporates/ann.html"

bot = Bot(token=BOT_TOKEN)

seen = set()

def send(msg):
    bot.send_message(chat_id=CHAT_ID, text=msg)

def fetch():
    headers = {"User-Agent": "Mozilla/5.0"}
    r = requests.get(URL, headers=headers, timeout=20)
    soup = BeautifulSoup(r.text, "html.parser")

    rows = soup.find_all("tr")

    data = []

    for row in rows:
        text = row.get_text(" ", strip=True)

        if text and ("EQUITY" in text.upper() or "F&O" in text.upper()):
            data.append(text)

    return data

while True:
    try:
        alerts = fetch()

        for a in alerts:
            if a not in seen:
                seen.add(a)
                send("📢 BSE ALERT:\n" + a)

        time.sleep(60)

    except Exception as e:
        print("Error:", e)
        time.sleep(10)
