import asyncio
import os

from aiogram import Bot, Dispatcher
from aiogram.filters import Command
from aiogram.types import Message
from dotenv import load_dotenv


load_dotenv()

TOKEN = os.getenv("TELEGRAM_BOT_TOKEN")

dp = Dispatcher()


@dp.message(Command("start"))
async def start(message: Message) -> None:
    await message.answer(
        "Salam! AZ Trading GPT botuna xos geldiniz.\n\n"
        "Emrlər:\n"
        "/help - komek\n"
        "/status - bot statusu"
    )


@dp.message(Command("help"))
async def help_command(message: Message) -> None:
    await message.answer(
        "Movcud emrler:\n"
        "/start - botu baslatmaq\n"
        "/help - komek\n"
        "/status - bot statusu"
    )


@dp.message(Command("status"))
async def status(message: Message) -> None:
    await message.answer("Bot aktivdir və isleyir.")


async def main() -> None:
    if not TOKEN:
        raise RuntimeError(
            "TELEGRAM_BOT_TOKEN tapilmadi. .env faylinda "
            "TELEGRAM_BOT_TOKEN=<bot-token> elave edin."
        )

    bot = Bot(token=TOKEN)
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
