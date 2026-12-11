
import os
import json
import urllib.parse
import urllib.request
import asyncio
from telegram import Bot, InlineKeyboardButton, InlineKeyboardMarkup

TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

bot = Bot(token=TOKEN)

MODELS = [
    "iphone 10", "iphone x", "iphone 11",
    "iphone 12", "iphone 13", "iphone 14",
    "iphone 15", "iphone 16"
]

def get_ads():
    # Поиск через публичные страницы Авито.
    # Источник объявлений подключим отдельно.
    return []

async def main():
    await bot.send_message(
        chat_id=CHAT_ID,
        text="🤖 Бот мониторинга iPhone в Омске запущен!"
    )

if __name__ == "__main__":
    asyncio.run(main())
