# Weather App with Live OpenWeather API

A beginner-friendly Python command-line project that retrieves live weather details and a 5-day forecast using the OpenWeatherMap API.

## Features
- Current temperature in Celsius
- Feels-like temperature
- Weather condition
- Humidity and wind speed
- 5-day forecast
- Handles invalid city names, API-key errors, and network errors

## Requirements
- Python 3.8 or newer
- Internet connection
- OpenWeatherMap API key

## Setup

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Install the dependency:

   ```bash
   pip install -r requirements.txt
   ```

4. Create an API key at https://openweathermap.org/api.
5. Set the API key as an environment variable.

### Windows PowerShell

```powershell
$env:OPENWEATHER_API_KEY="YOUR_API_KEY"
python weather_app.py
```

### Windows Command Prompt

```cmd
set OPENWEATHER_API_KEY=YOUR_API_KEY
python weather_app.py
```

### macOS / Linux

```bash
export OPENWEATHER_API_KEY="YOUR_API_KEY"
python weather_app.py
```

When prompted, enter a city name such as `Chennai`.

## Important
- Replace `YOUR_API_KEY` with your own API key.
- Do not upload your API key to GitHub.
- The 5-day forecast endpoint returns forecast data in 3-hour intervals; this project displays one entry for each day.

## Project structure

```text
weather_app_project/
├── weather_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Technologies
- Python
- Requests library
- OpenWeatherMap REST API
- JSON response parsing
