import requests

url="https://geocoding-api.open-meteo.com/v1/search"
city=input("enter a city name: ").strip()

params={"name": city,"count": 1}
response=requests.get(url, params=params, timeout=10)

data=response.json()
place=data["results"][0]

print("city",place["name"])
print("country", place["country"])
print("latitutde", place["latitude"])
print("longitude:", place["longitude"])
