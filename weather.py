import requests
from requests.exceptions import RequestException


GEOCODE_URL = "https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL = "https://api.open-meteo.com/v1/forecast"


def find_city(name):
    params = {"name": name, "count": 1}
    try:
        response = requests.get(GEOCODE_URL, params=params)
    except RequestException:
        print("Network error. Check your internet connection.")
        return None
    data = response.json()

    if "results" not in data:
        return None

    place = data["results"][0]
    return place["latitude"], place["longitude"]


city = input("Enter a city name: ")
location = find_city(city)

if location is None:
    print("City not found. Try another name.")
else:
    latitude, longitude = location
    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": "temperature_2m,wind_speed_10m",
        "daily": "temperature_2m_max,temperature_2m_min",
        "forecast_days": 5,
    }
    
    try:
        response = requests.get(WEATHER_URL, params=params)
    except RequestException:
        print("Network error. Check your internet connection.")
    else:
        current = response.json().get("current")
        if current is None:
            print("Weather data is not available right now. Try again later.")
        else:
            print("Temperature:", current["temperature_2m"], "°C")
            print("Wind speed:", current["wind_speed_10m"], "km/h")
            daily = response.json()["daily"]
            print("\n5-day forecast:")
            for day, high, low in zip(daily["time"], daily["temperature_2m_max"], daily["temperature_2m_min"]):
                print(f"{day}: high {high} °C, low {low} °C")