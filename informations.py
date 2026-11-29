import requests
from dotenv import load_dotenv
from os import getenv

load_dotenv()

INFO_KEY = getenv("INFO_KEY")
def info(word):
    url=f"https://api.restcountries.com/countries/v5"

    headers = {
        "Authorization": INFO_KEY
    }


    params={"q":word,
            "limit":5,}
    response = requests.get(url,params=params,headers=headers)
    ja=response.json()

    return ja

