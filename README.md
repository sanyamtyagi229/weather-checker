# Weather Checker

A command-line Python app that looks up a city by name and shows its current temperature, wind speed, and a 5-day forecast of high and low temperatures.

## Features

- Finds a city's coordinates using the Open-Meteo Geocoding API
- Fetches current temperature and wind speed from the Open-Meteo Weather API
- Shows a 5-day forecast with daily high and low temperatures
- Handles network errors and unknown city names without crashing

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows (use source .venv/bin/activate on Mac/Linux)
pip install requests
```

## Usage

```bash
python weather.py
```

Type a city name when prompted, for example `Delhi`.

## Example output

```
Enter a city name: Delhi
Temperature: 17.3 °C
Wind speed: 3.8 km/h

5-day forecast:
2026-12-23: high 21.4 °C, low 11.8 °C
2026-12-24: high 23.2 °C, low 12.6 °C
2026-12-25: high 24.4 °C, low 14.3 °C
2026-12-26: high 24.2 °C, low 15.0 °C
2026-12-27: high 21.8 °C, low 15.1 °C
```

## How it works

1. The city name is sent to the geocoding API, which returns latitude and longitude.
2. Those coordinates are sent to the weather API with a request for current and daily values.
3. The JSON response is read as a Python dictionary and the needed fields are printed.

## What I learned

- What an API is, and how a GET request with parameters works
- Reading JSON responses as dictionaries
- Using `try / except` to handle network errors
- Using `.get()` to read data safely when a key might be missing
- Using `zip()` to read several lists together

## Possible improvements

- Use a `requirements.txt` file to record the dependencies
- Let the user choose Celsius or Fahrenheit
- Add a simple web interface