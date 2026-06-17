import urllib.request
import json

def get_weather(city):
    """Fetch weather data using Open-Meteo (free, no API key needed)"""
    
    # Step 1: Get coordinates from city name using geocoding API
    geo_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1&language=en&format=json"
    
    try:
        with urllib.request.urlopen(geo_url, timeout=10) as response:
            geo_data = json.loads(response.read().decode())
    except Exception:
        print("❌ Network error! Check your internet connection.")
        return

    if "results" not in geo_data or not geo_data["results"]:
        print(f"❌ City '{city}' not found! Try another city name.")
        return

    location = geo_data["results"][0]
    lat = location["latitude"]
    lon = location["longitude"]
    country = location.get("country", "")
    full_name = location.get("name", city)

    # Step 2: Get weather data
    weather_url = (
        f"https://api.open-meteo.com/v1/forecast?"
        f"latitude={lat}&longitude={lon}"
        f"&current=temperature_2m,relative_humidity_2m,wind_speed_10m,weathercode"
        f"&daily=temperature_2m_max,temperature_2m_min,precipitation_sum"
        f"&timezone=auto&forecast_days=5"
    )

    try:
        with urllib.request.urlopen(weather_url, timeout=10) as response:
            weather_data = json.loads(response.read().decode())
    except Exception:
        print("❌ Could not fetch weather data. Try again later.")
        return

    current = weather_data["current"]
    daily = weather_data["daily"]

    # Weather code to description
    WMO_CODES = {
        0: "☀️  Clear Sky", 1: "🌤️  Mainly Clear", 2: "⛅ Partly Cloudy",
        3: "☁️  Overcast", 45: "🌫️  Foggy", 48: "🌫️  Icy Fog",
        51: "🌦️  Light Drizzle", 61: "🌧️  Slight Rain", 63: "🌧️  Moderate Rain",
        65: "🌧️  Heavy Rain", 71: "❄️  Slight Snow", 80: "🌦️  Rain Showers",
        95: "⛈️  Thunderstorm", 99: "⛈️  Heavy Thunderstorm"
    }

    code = current.get("weathercode", 0)
    condition = WMO_CODES.get(code, "🌡️  Unknown")

    print("\n" + "=" * 50)
    print(f"  🌍 Weather in {full_name}, {country}")
    print("=" * 50)
    print(f"  🌡️  Temperature : {current['temperature_2m']}°C")
    print(f"  💧 Humidity    : {current['relative_humidity_2m']}%")
    print(f"  💨 Wind Speed  : {current['wind_speed_10m']} km/h")
    print(f"  🌤️  Condition   : {condition}")
    print()

    # 5-day forecast
    print("  📅 5-DAY FORECAST:")
    print("  " + "-" * 45)
    for i in range(5):
        date = daily["time"][i]
        high = daily["temperature_2m_max"][i]
        low = daily["temperature_2m_min"][i]
        rain = daily["precipitation_sum"][i]
        print(f"  📆 {date}  ⬆️{high}°C  ⬇️{low}°C  🌧️{rain}mm")
    print("=" * 50)

def main():
    print("=" * 50)
    print("    🌤️  WEATHER APP - by Kumar")
    print("    Powered by Open-Meteo (Free API)")
    print("=" * 50)

    while True:
        print("\n🔹 OPTIONS:")
        print("  1. Check Weather")
        print("  2. Exit")

        choice = input("\nChoose (1-2): ").strip()

        if choice == "1":
            city = input("🏙️  Enter city name: ").strip()
            if city:
                get_weather(city)
            else:
                print("❌ Please enter a city name!")
        elif choice == "2":
            print("\n👋 Stay weather-aware!")
            break
        else:
            print("❌ Invalid choice!")

if __name__ == "__main__":
    main()
