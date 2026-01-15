import requests, os, time
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv
load_dotenv()

class APIDataCollector:
    def __init__(self, api_name):
        self.api_name = api_name
        self.session = requests.Session()

    def make_request(self, endpoint, params=None):
        url = "https://api.weather.yandex.ru/v2" + endpoint
        self.session.headers["X-Yandex-API-Key"] = os.getenv("YANDEX_WEATHER_API_KEY")
        return self.session.get(url, params=params).json()

    def save_to_csv(self, data, filename):
        os.makedirs(os.path.dirname(filename), exist_ok=True)
        pd.DataFrame(data).to_csv(filename, index=False, encoding="utf-8-sig")

class YandexWeatherCollector(APIDataCollector):

    def __init__(self):
        super().__init__('yandex_weather')

    def get_weather(self, city, lat, lon):
        yandex = self.make_request('/forecast', {
            'lat': lat, 'lon': lon, 'lang': 'ru_RU', 'limit': 1
        })

        if 'forecasts' in yandex:
            f = yandex['forecasts'][0]['parts']['day']
            return {
                'city': city,
                'temp_min': f['temp_min'],
                'temp_max': f['temp_max'],
                'condition': f['condition'],
                'source': 'Yandex'
            }

        # fallback — Open-Meteo
        meteourl = "https://api.open-meteo.com/v1/forecast"
        m = requests.get(meteourl, params={
            'latitude': lat,
            'longitude': lon,
            'daily': 'temperature_2m_min,temperature_2m_max',
            'timezone': 'auto'
        }).json()

        return {
            'city': city,
            'temp_min': m['daily']['temperature_2m_min'][0],
            'temp_max': m['daily']['temperature_2m_max'][0],
            'condition': 'fallback',
            'source': 'Open-Meteo'
        }

    def collect_multiple(self, cities):
        return [self.get_weather(*c) for c in cities]
