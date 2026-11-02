import requests
import pandas as pd

def fetch_weather_data(latitude, longitude, start_date, end_date, model="era5"):
    url = "https://archive-api.open-meteo.com/v1/archive"
    
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "start_date": start_date,
        "end_date": end_date,
        "daily": ["temperature_2m_max", "temperature_2m_min", "precipitation_sum"],
        "timezone": "auto",
        "models": model  # <- Добавили выбор модели
    }
    
    response = requests.get(url, params=params)
    
    if response.status_code == 200:
        data = response.json()
        df = pd.DataFrame(data["daily"])
        df["time"] = pd.to_datetime(df["time"])
        return df
    else:
        raise Exception(f"Ошибка при загрузке данных: {response.status_code}")

# Проверка работы (запускается только при прямом запуске файла)
if __name__ == "__main__":
    # Загружаем данные за 10 лет для Милана
    print("Загрузка данных за 2014-2024...")
    df = fetch_weather_data(45.4642, 9.1900, "2014-01-01", "2024-12-31", model="era5")
    
    print(f"Загружено {len(df)} дней.")
    print("\nПервые 5 строк:")
    print(df.head())
    print("\nПоследние 5 строк:")
    print(df.tail())
    print("\nСредняя максимальная температура за весь период:")
    print(df["temperature_2m_max"].mean())
