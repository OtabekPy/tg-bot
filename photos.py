import requests
from dotenv import load_dotenv
from os import getenv
from pprint import pprint as print
load_dotenv()

PHOTO_KEY=getenv("PHOTO_KEY")

def country(words):
    url="https://api.unsplash.com/search/photos"
    headers = {
        "Authorization": f"Client-ID {PHOTO_KEY}"
    }
    params = {"query":words,
              "page":5}
    response = requests.get(url,headers=headers,params=params)
    re=response.json()
    return re
