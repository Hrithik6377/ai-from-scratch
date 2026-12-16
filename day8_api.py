# from fastapi import FastAPI

# app= FastAPI(title="My First AI Backend")

# @app.get("/")
# def home():
#     return {"status": "online", "day": 8}

# @app.get("/hello/{name}")
# def say_hello(name: str):
#     return {"message": f"welcome to week 2, {name}!"}


# from datetime import datetime
# from fastapi import FastAPI, HTTPException
# from storage import load_json_safe, save_json
# from weather_api import get_city_weather

# app=FastAPI(title =" My First AI Backend")
# HISTORY_FILE="weather_history.json"

# @app.get("/")
# def home():
#     return{"status": "online", "day": 8}

# @app.get("/hello/{name}")
# def say_hello(name : str):
#     return {"message": f"welcome to week 2, {name}!"}

# @app.get("/weather")
# def get_weather(city:str ="panaji",save:bool= False):
#     weather = get_city_weather(city)

#     if weather is None:
#         raise HTTPException(
#             status_code=404,
#             detail=f"could not find weather for '{city}'",
#         )
#     if save:
#         weather["checked_at"]=datetime.now().strftime("%Y-%m-%d %H:%M")
#         history = load_json_safe(HISTORY_FILE,[])
#         history.append(weather)
#         save_json(HISTORY_FILE, history)

#     return weather

# @app.get("/history")
# def get_history():
#     history=load_json_safe(HISTORY_FILE, [])
#     return{"count": len(history),"entries": history}

from datetime import datetime
from fastapi import FastAPI, HTTPException
from storage import load_json_safe, save_json
from weather_api import get_city_weather
from pydantic import BaseModel

app=FastAPI(title =" My First AI Backend")
HISTORY_FILE="weather_history.json"

@app.get("/")
def home():
    return{"status": "online", "day": 8}

@app.get("/hello/{name}")
def say_hello(name : str):
    return {"message": f"welcome to week 2, {name}!"}

@app.get("/weather")
def get_weather(city:str ="panaji",save:bool= False):
    weather = get_city_weather(city)

    if weather is None:
        raise HTTPException(
            status_code=404,
            detail=f"could not find weather for '{city}'",
        )
    if save:
        weather["checked_at"]=datetime.now().strftime("%Y-%m-%d %H:%M")
        history = load_json_safe(HISTORY_FILE,[])
        history.append(weather)
        save_json(HISTORY_FILE, history)

    return weather

@app.get("/history")
def get_history():
    history=load_json_safe(HISTORY_FILE, [])
    return{"count": len(history),"entries": history}

class WeatherLogRequest(BaseModel):
    city:str
    note: str=""

@app.post("/weather")
def log_weather(payload: WeatherLogRequest):
    weather=get_city_weather(payload.city)

    if weather is None:
        raise HTTPException(
            status_code=404,
            detail=f"could not find weather for '{payload.city}'",
        )
    weather["checked_at"]=datetime.now().strftime("%Y-%m-%d %H:%M")
    weather["note"]=payload.note

    history = load_json_safe(HISTORY_FILE,[])
    history.append(weather)
    save_json(HISTORY_FILE, history)

    return{"saved": True, "entry":weather}
