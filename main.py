import asyncio
import logging
from os import getenv
from dotenv import load_dotenv

from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart
from aiogram.filters import Command
from aiogram.types import Message

dp = Dispatcher()
load_dotenv()

@dp.message(CommandStart())
async def start(message: Message) -> None:
        await message.answer_photo(
        photo="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRf5Pp2A5sV42EU-u022hEbJKZO1TfxpA5vV3I83xbGAg&s=10",
        caption=("This is a test message \n\n"
                 "I Will Add Here Bank Infos \n"
                 "Here is infos AND Comands \n"
                 "/About \n"


                 )
    )
@dp.message(Command("Joking"))
async def joking(message: Message) -> None:
    await message.answer_animation(
        animation="https://mir-s3-cdn-cf.behance.net/project_modules/fs/ad729257441295.59d5dfd3722b2.gif"
     )
@dp.message(Command("About"))
async def about(message: Message) -> None:
    await message.answer("The bot was create dto search infos and other things")



async def main() -> None:
    bot = Bot(token=getenv("BOT_TOKEN"))
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())