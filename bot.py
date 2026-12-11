
import os
import asyncio
import requests
from telegram import Bot

TOKEN = os.environ["BOT_TOKEN"]
CHAT_ID = os.environ["CHAT_ID"]

URL = "https://www.avito.ru/omsk/telefony/mobilnye_telefony/apple-ASgBAgICAkS0wA3OqzmwwQ2I_Dc"

async def main():
    bot = Bot(token=TOKEN)

    try:
        response = requests.get(
            URL,
            headers={"User-Agent": "Mozilla/5.0"},
            timeout=30
        )

        if response.status_code == 200:
            message = (
                "✅ Авито доступно!\n"
                "Получена страница поиска Apple в Омске.\n"
                f"Размер страницы: {len(response.text)} символов."
            )
        else:
            message = (
                f"⚠️ Авито ответило кодом {response.status_code}."
            )

    except Exception as error:
        message = f"❌ Ошибка подключения: {error}"

    await bot.send_message(chat_id=CHAT_ID, text=message)

if __name__ == "__main__":
    asyncio.run(main())
