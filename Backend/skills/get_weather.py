import requests

def get_weather_info(city="Ludhiana"):
    """Fetch the weather information for a given city."""
    # NOTE: Replace with your actual OpenWeatherMap API key
    api_key = "51c1945f987ecf18ad879e8906d669f5"
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"

    try:
        response = requests.get(url)
        response.raise_for_status()
        data = response.json()

        if data["cod"] != 200 and data["cod"] != "200":
             return f"Sorry, I couldn't find weather for {city}."

        weather_desc = data['weather'][0]['description']
        temp = data['main']['temp']
        return f"The current temperature in {city} is {temp}°C with {weather_desc}."

    except requests.RequestException as e:
        print(f"API Request Error: {e}")
        return "Sorry, I couldn't fetch the weather information right now."