import logging
import os
from aiogram import Bot, Dispatcher
import asyncio

from handler import router


TOKEN = os.getenv("TOKEN")
bot = Bot(token=TOKEN)
dp = Dispatcher()


async def main():
    dp.include_router(router)
    await dp.start_polling(bot)

if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, filename="bot.log", filemode="a")
    asyncio.run(main())