from datetime import datetime
from pathlib import Path
from storage import load_json_safe, save_json
from weather_api import get_city_weather

HISTORY_FILE =Path("weather_history.json")

def check_weather():
    city = input("enter the city name: ").strip()
    if not city:
        print("city name cannot be empty:")
        return

    weather = get_city_weather(city)
    if not weather:
        return

    weather["checked_at"]= datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    print("\n -- live weather --")
    print("location:", weather["city"]+",",weather["country"])
    print("temperature:", weather["temperature_c"],"C")
    print("wind speed:", weather["wind_kmh"],"km/h")
    print("checked at:", weather["checked_at"])

    history=load_json_safe(HISTORY_FILE, [])
    history.append(weather)
    save_json(HISTORY_FILE, history)
    print("saved to weather_history.json")

def view_history():
    history=load_json_safe(HISTORY_FILE, [])
    if not history:
        print("\n no weather lookups saved yet.")
        return

    print("\n -- weather history --")
    count =1 
    for entry in history:
        print(f"{count}. [{entry['checked_at']}] {entry['city']}, {entry['country']} "  # Add spaces around country
              f"- {entry['temperature_c']} C, wind {entry['wind_kmh']} km/h")  # Print temp and wind cleanly
        count +=1

def main():
    while True:
        print("\n -- live weather CLI -- ")
        print("1. check live weather")
        print("2. view search hitory")
        print("3. exit")

        choice = input("choose an option: ").strip()

        if choice =="1":
            check_weather()
        elif choice =="2":
            view_history()
        elif choice =="3":
            print("good bye")
            break
        else:
            print("invalid choice.")

if __name__ == "__main__":
    main()


              
