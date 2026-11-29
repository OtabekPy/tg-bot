import requests
from dotenv import load_dotenv
from pprint import pprint as print
from os import getenv
load_dotenv()


import requests


def longtitude(name):
    url = "https://geocoding-api.open-meteo.com/v1/search"
    params = {"name": name}

    javob = requests.get(url, params=params)
    kk = javob.json()

    latitude = kk["results"][0]["latitude"]
    longitude = kk["results"][0]["longitude"]

    return latitude, longitude


def getWeather(a):
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": a[0],
        "longitude": a[1],
        "daily": "temperature_2m_max,temperature_2m_min",
        "timezone": "auto",
        "forecast_days": 7,
        "temperature_unit": "fahrenheit",
        "current": "temperature_2m"
    }

    response = requests.get(url, params=params)
    we = response.json()

    return we
