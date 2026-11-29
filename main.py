
import asyncio
import logging
import requests

from os import getenv
from dotenv import load_dotenv

from weather import longtitude, getWeather
from informations import info
from aiogram import Bot, Dispatcher
from aiogram.filters import CommandStart, Command
from photos import country
from aiogram.types import Message

load_dotenv()

dp = Dispatcher()


@dp.message(CommandStart())
async def start(message: Message):
    await message.answer_photo(
        photo="https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRf5Pp2A5sV42EU-u022hEbJKZO1TfxpA5vV3I83xbGAg&s=10",
        caption=(
            "This is a test message\n\n"
            "I Will Add Here Bank Infos\n"
            "Here is infos AND Commands\n"
            "/about"
        )
    )


@dp.message(Command("joking"))
async def joking(message: Message):
    await message.answer_animation(
        animation="https://mir-s3-cdn-cf.behance.net/project_modules/fs/ad729257441295.59d5dfd3722b2.gif"
    )


@dp.message(Command("about"))
async def about(message: Message):
    await message.answer(
        "The bot was created to search information and other things."
    )


@dp.message(Command("weather"))
async def weather(message: Message):
    parts = message.text.split(maxsplit=1)

    if len(parts) < 2:
        await message.answer("Example: /weather Riga")
        return

    city = parts[1]


    if not city:
        await message.answer("Please enter a city name.")
        return

    try:
        a = longtitude(city)
        we = getWeather(a)

        daily = we["daily"]
        current = we["current"]

        text = (
            f"Location: {we['timezone']}\n"
            f"Current: {current['temperature_2m']} °F\n\n"
            f"The Temperature For Today:\n"
            f"Date: {daily['time'][0]}\n"
            f"Temperature MAX: {daily['temperature_2m_max'][0]} °F\n"
            f"Temperature MIN: {daily['temperature_2m_min'][0]} °F"
        )

        await message.answer(text)

    except (KeyError, IndexError, TypeError):
        await message.answer("City not found. Please try again.")

    except requests.RequestException as e:
        await message.answer(f"API Error: {e}")

@dp.message(Command("info"))
async def infor(message: Message) -> None:
    parts = message.text.split(maxsplit=1)

    if len(parts) < 2:
        await message.answer("Example: /info Latvia")
        return

    word = parts[1]

    if not word:
        await message.answer("Please enter a country name.")
        return

    try:
        bb = info(word)
        country_data = bb["data"]["objects"][0]

        text = (
            f"Country: {country_data['names']['common']}\n"
            f"Capital: {country_data['capitals'][0]['name']}\n"
            f"Population: {country_data['population']}\n"
            f"Region: {country_data['region']}\n"
            "\nCurrency:\n"
        )

        for currency in country_data["currencies"]:
            text += (
                f"Code: {currency['code']}\n"
                f"Name: {currency['name']}\n"
                f"Symbol: {currency['symbol']}\n"
            )

        flag = country_data["flag"]
        text += f"\nFlag: {flag['emoji']}\n"
        text += f"Flag URL: {flag['url_png']}"

        await message.answer(text)

    except (KeyError, IndexError, TypeError):
        await message.answer("Country not found. Please try again.")


@dp.message(Command("photos"))
async def get_photos(message: Message) -> None:
    parts = message.text.split(maxsplit=1)

    if len(parts) < 2:
        await message.answer("Example: /info Latvia")
        return

    words = parts[1]

    if not words:
        await message.answer("Please enter a country name.")
        return
    try:
        bs=country(words)

        for photo in bs["results"][:10]:
            image_url = photo["urls"]["regular"]
            description = photo["alt_description"]

            await message.answer_photo(
                photo=image_url,
                caption=description
            )
    except TypeError:
        await message.answer("Nice try!")

async def main():
    bot = Bot(token=getenv("BOT_TOKEN"))
    await dp.start_polling(bot)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    asyncio.run(main())
