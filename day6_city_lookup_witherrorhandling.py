import requests

url = "https://geocoding-api.open-meteo.com/v1/search"

def main():
    city= input("enter the city name: ").strip()
    params={"name":city,"count":1}

    try:
        response=requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        data = response.json()
    except requests.exceptions.RequestException as err:
        print("network or API error:", err)
        return

    results= data.get("results")
    if not results:
        print("city not found:", city)
        return

    place= results[0]
    print("City:", place["name"])  
    print("Country:", place["country"])  
    print("Latitude:", place["latitude"])  
    print("Longitude:", place["longitude"])

if __name__ == "__main__":
    main()
