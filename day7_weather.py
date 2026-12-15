import argparse
from datetime import datetime
from storage import load_json_safe, save_json
from weather_api import get_city_weather

HISTORY_FILE = "weather_history.json"

def show_history():
    history=load_json_safe(HISTORY_FILE,[])

    if not history:
        print("no weather history saved yet. ")
        return

    for count,entry in enumerate(history,start=1):
        time=entry["checked_at"]
        city=entry["city"]
        country=entry["country"]
        temp=entry["temperature_c"]
        wind=entry["wind_kmh"]

        print(f"{count}. [{time}] {city},{country} - {temp} C,wind {wind} km/h")

def check_city(city_name):
    weather=get_city_weather(city_name)

    if weather is None:
        print(f"could not fetch weather for '{city_name}'.")
        return

    weather["checked_at"]=datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    city=weather["city"]
    country=weather["country"]
    temp=weather["temperature_c"]
    wind=weather["wind_kmh"]
    print(f"{city},{country}: {temp} C, wind {wind} km/h")

    history=load_json_safe(HISTORY_FILE,[])
    history.append(weather)
    save_json(HISTORY_FILE, history)

def main():
    parser=argparse.ArgumentParser(description="command-line weather tool")

    parser.add_argument("--city", help="city name to fetch live weather for")
    parser.add_argument("--history", action="store_true", help="show past weather lookups")

    args=parser.parse_args()
    if args.city:
     check_city(args.city)
    if args.history:
     show_history()
    if not args.city and not args.history:
     parser.print_help()

if __name__ == "__main__":
   main()