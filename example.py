"""""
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
"""
from wsgiref import headers

"""""
import requests
from pprint import pprint as print
from os import getenv
from dotenv import load_dotenv
load_dotenv()
API_KEY = getenv("API_KEY")
url="https://api.restcountries.com/countries/v5"
aa=input("Enter: ")
headers = {'Authorization':API_KEY}
params={"q":aa}
responses = requests.get(url,headers=headers, params=params)
a=responses.json()
print(a)
"""


import requests
from dotenv import load_dotenv
from os import getenv
from pprint import pprint as print
load_dotenv()
API_KEY = getenv("API_KEY")
url="https://api.open-meteo.com/v1/forecast"
params={"temperature_unit":"celsius",   
        "latitude": 56.946,
        "longitude":  24.10589,
        "current":"temperature_2m"
            }
responses = requests.get(url, params=params)
a=responses.json()
print(a)
