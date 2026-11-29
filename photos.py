import requests
from dotenv import load_dotenv
from os import getenv
from pprint import pprint as print
load_dotenv()

PHOTO_KEY=getenv("PHOTO_KEY")

def photos():
    url="https://api.unsplash.com/search/photos"
    photos=input("Enter the Country: ")
    headers = {
        "Authorization": f"Client-ID {PHOTO_KEY}"
    }
    params = {"query":photos,
              "page":5}
    response = requests.get(url,headers=headers,params=params)
    re=response.json()
    for photo in re["results"][:10]:
        image_url = photo["urls"]["regular"]
        description = photo["alt_description"]

        print(description)
        print(image_url)
photos()