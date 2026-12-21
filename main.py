import asyncio
import logging
import os
from aiogram import Bot, Dispatcher, types
from aiogram.filters import Command
from aiohttp import web

logging.basicConfig(level=logging.INFO)

BOT_TOKEN = "9187715782:AAGkssKesTgXuPDEXBzbivxpit90Jgs-fa0"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

@dp.message(Command("start"))
async def cmd_start(message: types.Message):
    await message.answer(
        "Привет! 👋\nЯ — полезный помощник Максима.\nНажми /help, чтобы увидеть, что я умею."
    )

@dp.message(Command("help"))
async def cmd_help(message: types.Message):
    await message.answer(
        "Вот что я умею:\n/start — запустить помощника\n/help — помощь\n/about — о боте"
    )

@dp.message(Command("about"))
async def cmd_about(message: types.Message):
    await message.answer("Это бот-помощник Максима. Создан для полезных советов и напоминаний.")

async def handle(request):
    return web.Response(text="Bot is running!")

async def main():
    port = int(os.environ.get("PORT", 8080))
    app = web.Application()
    app.router.add_get("/", handle)
    runner = web.AppRunner(app)
    await runner.setup()
    site = web.TCPSite(runner, "0.0.0.0", port)
    await site.start()
    print(f"Веб-сервер запущен на порту {port}")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
