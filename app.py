import requests
from flask import Flask, render_template, request

app = Flask(__name__)

def get_weather(city):
    try:
        geo_url = "https://geocoding-api.open-meteo.com/v1/search"
        geo = requests.get(
            geo_url,
            params={"name": city, "count": 1},
            timeout=15
        ).json()

        if not geo.get("results"):
            return None, "City not found!"

        place = geo["results"][0]

        url = "https://api.open-meteo.com/v1/forecast"
        params = {
            "latitude": place["latitude"],
            "longitude": place["longitude"],
            "current": "temperature_2m,relative_humidity_2m,wind_speed_10m"
        }

        data = requests.get(url, params=params, timeout=15).json()
        current = data["current"]

        weather = (
            f"Temperature: {current['temperature_2m']} °C\n"
            f"Humidity: {current['relative_humidity_2m']}%\n"
            f"Wind Speed: {current['wind_speed_10m']} km/h"
        )

        return weather, None

    except Exception:
        return None, "Unable to get weather. Please try again."


@app.route("/", methods=["GET", "POST"])
def home():
    city = ""
    weather = None
    error = None

    if request.method == "POST":
        city = request.form.get("city", "").strip()

        if not city:
            error = "Please enter a city name."
        else:
            weather, error = get_weather(city)

    return render_template(
        "index.html",
        weather=weather,
        error=error,
        city=city
    )


if __name__ == "__main__":
    app.run(debug=True)
