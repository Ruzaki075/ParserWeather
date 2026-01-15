from collecting_from_api.api_collector import YandexWeatherCollector
from utils.config import CITIES

collector = YandexWeatherCollector()
data = collector.collect_multiple(CITIES)

collector.save_to_csv(data, 'collecting_from_api/data/yandex_weather.csv')
print("API сбор выполнен.")
