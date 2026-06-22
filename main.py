import requests
from pprint import pprint
import datetime

from dotenv import load_dotenv
import os

load_dotenv()
APP_ID : str = os.getenv("APP_ID") or ""
API_KEY : str = os.getenv("API_KEY") or ""
SHEETY_TOKEN : str = os.getenv("SHEETY_TOKEN") or ""
SHEETY_URL : str  = os.getenv("SHEETY_URL") or ""

base_url = "https://app.100daysofpython.dev"

endpoint = "/v1/nutrition/natural/exercise"
req_headers = {
    "x-app-id" : APP_ID,
    "x-app-key" : API_KEY,
}

body = {
    "query" : str(input("What exercise you did today: "))
}

response = requests.post(url=base_url+endpoint, json=body, headers=req_headers)
result = response.json()
pprint(result)

today = datetime.datetime.now()
today_date = today.strftime("%d/%m/%Y")
time = today.strftime("%H:%M:%S")

sheety_headers = {
    "Authorization" : "Bearer " + SHEETY_TOKEN,
    "Content-Type" : "application/json",
}
sheety_body = {
    "workout" : {
        "date" : today_date,
        "time" : time,
        "exercise" : result["exercises"][0]["name"].title(),
        "duration" : result["exercises"][0]["duration_min"],
        "calories" : result["exercises"][0]["nf_calories"],
    }
}

response = requests.post(url=SHEETY_URL, json=sheety_body, headers=sheety_headers)
pprint(response.json())
