from os import getenv
from dotenv import load_dotenv
import requests
from pprint import pprint as print
load_dotenv()
API_KEY = getenv('API_KEY')
url=f"https://v6.exchangerate-api.com/v6/{API_KEY}/pair/EUR/GBP/100"
response=requests.get(url)
a=response.json()
print(a["conversion_result"])