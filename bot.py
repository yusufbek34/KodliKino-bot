from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
import asyncio
import json

with open("kino.json", "r") as file:
    kinolar = json.load(file)

TOKEN = "9003399343:AAG6wTpWmusXKRbMMA9mKm0ETnSP7vspCx8"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Assalomu alaykum! 🎬 Kino botga xush kelibsiz.\n\nKino kodini yuboring.")

@dp.message()
async def kino(message: Message):
    kod = message.text

    if kod in kinolar:
        await message.answer_video(kinolar[kod])
    else:
        await message.answer("Bunday kino kodi topilmadi ❌")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
