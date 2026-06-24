import requests

API_KEY = "YOUR_API_KEY"   # You can leave this as-is
BASE_URL = "https://api.openweathermap.org/data/2.5/weather"

def get_weather(city):
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(BASE_URL, params=params, timeout=5)
        data = response.json()

        # If API fails or key is invalid → fallback
        if data.get("cod") != 200:
            print("\n⚠️ Real API failed — using simulated weather data.\n")
            return fake_weather(city)

        print("\n--- Weather Report (Real API) ---")
        print("City:", data["name"])
        print("Temperature:", data["main"]["temp"], "°C")
        print("Feels Like:", data["main"]["feels_like"], "°C")
        print("Weather:", data["weather"][0]["description"].title())
        print("Humidity:", data["main"]["humidity"], "%")
        print("Wind Speed:", data["wind"]["speed"], "m/s")

    except Exception:
        print("\n⚠️ API unreachable — using simulated weather data.\n")
        return fake_weather(city)


def fake_weather(city):
    print("--- Weather Report (Simulated) ---")
    print("City:", city.title())
    print("Temperature: 18 °C")
    print("Feels Like: 17 °C")
    print("Weather: Clear Sky")
    print("Humidity: 55%")
    print("Wind Speed: 3.2 m/s")
    return


if __name__ == "__main__":
    city = input("Enter city name: ")
    get_weather(city)
