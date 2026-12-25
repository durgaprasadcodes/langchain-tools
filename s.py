import requests
import os
from dotenv import load_dotenv

load_dotenv(override=True)

url = "https://api.openweathermap.org/data/2.5/weather"

params = {
    "q": "Hyderabad,IN",
    "appid": os.getenv("OPENWEATHERMAP_API_KEY"),
    "units": "metric",
}

response = requests.get(url, params=params)

print("Status:", response.status_code)
print(response.json())
