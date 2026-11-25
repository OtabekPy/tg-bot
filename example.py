import requests
from os import getenv
from dotenv import load_dotenv
from pprint import pprint as print
load_dotenv()

API_KEY = getenv("API_KEY")
url = "https://api.open-meteo.com/v1/forecast"
params = {
	"latitude": 52.52,
	"longitude": 13.41,
	"hourly": "temperature_2m",
	"utm_source": "chatgpt.com",
    "current":"chatgpt.com"
}
responses = requests.get(url, params = params)
a=responses.json()
print(a)