import os
import requests

BASE_URL = "https://api.openweathermap.org/data/2.5"


def get_weather(city, api_key):
    """Fetch current weather details for a city."""
    url = f"{BASE_URL}/weather"
    params = {"q": city, "appid": api_key, "units": "metric"}
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def get_forecast(city, api_key):
    """Fetch the 5-day forecast (provided in 3-hour intervals)."""
    url = f"{BASE_URL}/forecast"
    params = {"q": city, "appid": api_key, "units": "metric"}
    response = requests.get(url, params=params, timeout=10)
    response.raise_for_status()
    return response.json()


def display_weather(data):
    print("\n========== CURRENT WEATHER ==========")
    print(f"City        : {data['name']}, {data['sys']['country']}")
    print(f"Condition   : {data['weather'][0]['description'].title()}")
    print(f"Temperature : {data['main']['temp']} °C")
    print(f"Feels like  : {data['main']['feels_like']} °C")
    print(f"Humidity    : {data['main']['humidity']}%")
    print(f"Wind speed  : {data['wind']['speed']} m/s")
    print("=====================================")


def display_forecast(data):
    print("\n========== 5-DAY FORECAST ==========")
    # Show one forecast entry per day, near 12:00 when available.
    shown_days = set()
    for item in data["list"]:
        date = item["dt_txt"].split(" ")[0]
        hour = item["dt_txt"].split(" ")[1]
        if date not in shown_days and ("12:00:00" in hour or len(shown_days) == 0):
            desc = item["weather"][0]["description"].title()
            temp = item["main"]["temp"]
            print(f"{date} | {desc} | {temp} °C")
            shown_days.add(date)
        if len(shown_days) == 5:
            break
    print("====================================")


def main():
    api_key = os.getenv("OPENWEATHER_API_KEY")
    if not api_key:
        print("API key not found.")
        print("Set the OPENWEATHER_API_KEY environment variable using your OpenWeather API key.")
        return

    city = input("Enter city name: ").strip()
    if not city:
        print("Please enter a city name.")
        return

    try:
        current = get_weather(city, api_key)
        forecast = get_forecast(city, api_key)
        display_weather(current)
        display_forecast(forecast)
    except requests.exceptions.HTTPError as error:
        if error.response is not None and error.response.status_code == 404:
            print("City not found. Please check the city name and try again.")
        elif error.response is not None and error.response.status_code == 401:
            print("Invalid API key. Check your OpenWeather API key.")
        else:
            print(f"Weather API error: {error}")
    except requests.exceptions.RequestException as error:
        print(f"Network error. Please check your internet connection: {error}")
    except (KeyError, ValueError) as error:
        print(f"Could not read the weather data: {error}")


if __name__ == "__main__":
    main()
