from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.types import Message
import asyncio

TOKEN = "9003399343:AAG6wTpWmusXKRbMMA9mKm0ETnSP7vspCx8"

bot = Bot(token=TOKEN)
dp = Dispatcher()

@dp.message(CommandStart())
async def start(message: Message):
    await message.answer("Assalomu alaykum! 🎬 Kino botga xush kelibsiz.\n\nKino kodini yuboring.")

@dp.message()
async def kino(message: Message):
    await message.answer(f"Siz yuborgan kod: {message.text}")

async def main():
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
