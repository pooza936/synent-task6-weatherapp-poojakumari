# 🌤️ Weather App

A Python command-line weather app that shows **real-time weather + 5-day forecast** for any city in the world — **No API key required!**

---

## 🎯 Features

- 🌡️ Current temperature, humidity, wind speed
- 🌤️ Weather condition (Clear, Rainy, Stormy, etc.)
- 📅 5-day daily forecast
- 🌍 Works for any city worldwide
- 🔑 **No API key needed** (uses free Open-Meteo API)

---

## 🛠️ Requirements

- Python 3.6 or higher
- Internet connection
- No extra libraries needed (uses built-in `urllib`, `json`)

---

## 🚀 How to Run

1. **Clone the repo:**
   ```bash
   git clone https://github.com/YOUR_USERNAME/weather-app.git
   cd weather-app
   ```

2. **Run the app:**
   ```bash
   python weather.py
   ```

3. **Enter a city name:**
   ```
   🏙️  Enter city name: Mumbai
   ```

---

## 📁 Project Structure

```
weather-app/
│
├── weather.py     # Main application file
└── README.md      # This file
```

---

## 💡 Example Output

```
==================================================
  🌍 Weather in Mumbai, India
==================================================
  🌡️  Temperature : 32°C
  💧 Humidity    : 78%
  💨 Wind Speed  : 15 km/h
  🌤️  Condition   : ⛅ Partly Cloudy

  📅 5-DAY FORECAST:
  ---------------------------------------------
  📆 2025-06-17  ⬆️34°C  ⬇️27°C  🌧️2.1mm
  📆 2025-06-18  ⬆️33°C  ⬇️26°C  🌧️0.0mm
  ...
==================================================
```

---

## 🌐 API Used

- **Geocoding:** [Open-Meteo Geocoding API](https://open-meteo.com/en/docs/geocoding-api)
- **Weather:** [Open-Meteo Forecast API](https://open-meteo.com/en/docs)
- 100% Free, no sign-up needed!

---

## 🧠 What You'll Learn

- Making HTTP requests without third-party libraries
- Parsing JSON data
- Working with APIs
- Error handling

---

## 🙋 Author

**Kumar** — Beginner Python Developer  
GitHub: [@YOUR_USERNAME](https://github.com/YOUR_USERNAME)

---

## ⭐ Give a Star!

If this helped you, please ⭐ the repository!
