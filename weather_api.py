import requests

GEO_URL="https://geocoding-api.open-meteo.com/v1/search"
WEATHER_URL="https://api.open-meteo.com/v1/forecast"

def get_city_weather(city):

    geo_params={"name": city, "count": 1}
    try:
        geo_response=requests.get(GEO_URL, params=geo_params,timeout=10)
        geo_response.raise_for_status()
        geo_data=geo_response.json()
    except requests.exceptions.RequestException as err:
        print("network error while searching:", err)
        return

    results=geo_data.get("results")
    if not results:
        print("city not found:", city)
        return None

    place=results[0]
    lat=place["latitude"]
    lon=place["longitude"]

    weather_params={
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,wind_speed_10m",
    }
    try:
        weather_response=requests.get(WEATHER_URL,params=weather_params, timeout=10)
        weather_response.raise_for_status()
        weather_data=weather_response.json()
    except requests.exceptions.RequestException as err:
        print("network error while fetching it:", err)
        return None

    current = weather_data["current"]

    return {
        "city":place["name"],
        "country": place.get("country", "unknown"),
        "temperature_c": current["temperature_2m"],
        "wind_kmh": current["wind_speed_10m"],
    }