# from datetime import datetime
# from storage import load_json_safe, save_json
# from pydantic import BaseModel, ConfigDict, Field
# from fastapi import FastAPI, HTTPException
# from weather_api import get_city_weather

# app=FastAPI(title="Weather API - Day 9")
# HISTORY_FILE="weather_history.json"

# class WeatherLogRequest(BaseModel):
#     model_config=ConfigDict(
#         str_strip_whitespace=True,
#         extra="forbid",
#     )
#     city: str =Field(min_length=2,max_length=50)
#     note: str =Field(default="",max_length=200)

# def save_weather_entry(weather):
#     weather["checked_at"]=datetime.now().strftime("%Y-%m-%d %H:%M")
#     history=load_json_safe(HISTORY_FILE,[])
#     history.append(weather)
#     save_json(HISTORY_FILE,history)

# @app.get("/")
# def home():
#     return{"status": "online","day":9}

# @app.get("/weather")
# def get_weather(city:str = "panaji", save: bool = False):
#     weather= get_city_weather(city)

#     if weather is None:
#         raise HTTPException(
#             status_code=404,
#             detail=f"could not find weather for '{city}'",
#         )
#     if save:
#         save_weather_entry(weather)
#     return weather

# @app.get("/history")
# def get_history():
#     history=load_json_safe(HISTORY_FILE,[])
#     return{"count":len(history),"entries":history}

# @app.post("/weather")
# def log_weather(payload: WeatherLogRequest):
#     weather = get_city_weather(payload.city)

#     if weather is None:
#         raise HTTPException(
#             status_code=404,
#             detail=f"Could not find weather for '{payload.city}'",
#         )
#     if payload.note:
#         weather["note"]=payload.note

#     save_weather_entry(weather)

#     return{"saved":True, "entry":weather}



# from datetime import datetime
# from storage import load_json_safe, save_json
# from pydantic import BaseModel, ConfigDict, Field, field_validator
# from fastapi import FastAPI, HTTPException
# from weather_api import get_city_weather

# app=FastAPI(title="Weather API - Day 9")
# HISTORY_FILE="weather_history.json"

# class WeatherLogRequest(BaseModel):
#     model_config=ConfigDict(
#         str_strip_whitespace=True,
#         extra="forbid",
#     )
#     city: str =Field(min_length=2,max_length=50)
#     note: str =Field(default="",max_length=200)

#     @field_validator("city")
#     @classmethod
#     def validate_city_name(clas, value: str) -> str:
#         if any(char.isdigit() for char in value):
#             raise ValueError("city name cannot contain numbers")
#         if not any(char.isalpha() for char in value):
#             raise ValueError("city name must contain letters")
#         return value.title()

# def save_weather_entry(weather):
#     weather["checked_at"]=datetime.now().strftime("%Y-%m-%d %H:%M")
#     history=load_json_safe(HISTORY_FILE,[])
#     history.append(weather)
#     save_json(HISTORY_FILE,history)

# @app.get("/")
# def home():
#     return{"status": "online","day":9}

# @app.get("/weather")
# def get_weather(city:str = "panaji", save: bool = False):
#     weather= get_city_weather(city)

#     if weather is None:
#         raise HTTPException(
#             status_code=404,
#             detail=f"could not find weather for '{city}'",
#         )
#     if save:
#         save_weather_entry(weather)
#     return weather

# @app.get("/history")
# def get_history():
#     history=load_json_safe(HISTORY_FILE,[])
#     return{"count":len(history),"entries":history}

# @app.post("/weather")
# def log_weather(payload: WeatherLogRequest):
#     weather = get_city_weather(payload.city)

#     if weather is None:
#         raise HTTPException(
#             status_code=404,
#             detail=f"Could not find weather for '{payload.city}'",
#         )
#     if payload.note:
#         weather["note"]=payload.note

#     save_weather_entry(weather)

#     return{"saved":True, "entry":weather}





from datetime import datetime
from storage import load_json_safe, save_json
from pydantic import BaseModel, ConfigDict, Field, field_validator
from fastapi import FastAPI, HTTPException
from weather_api import get_city_weather

app=FastAPI(title="Weather API - Day 9")
HISTORY_FILE="weather_history.json"

class WeatherLogRequest(BaseModel):
    model_config=ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )
    city: str =Field(min_length=2,max_length=50)
    note: str =Field(default="",max_length=200)

    @field_validator("city")
    @classmethod
    def validate_city_name(clas, value: str) -> str:
        if any(char.isdigit() for char in value):
            raise ValueError("city name cannot contain numbers")
        if not any(char.isalpha() for char in value):
            raise ValueError("city name must contain letters")
        return value.title()

class WeatherResponse(BaseModel):
    city:str
    country:str
    temperature_c:float
    wind_kmh:float 
    checked_at:str | None = None
    Note:str | None = None

class SavedWeatherResponse(BaseModel):
    saved:bool
    entry: WeatherResponse

class HistoryResponse(BaseModel):
    count:int
    entries: list[WeatherResponse]

def save_weather_entry(weather):
    weather["checked_at"]=datetime.now().strftime("%Y-%m-%d %H:%M")
    history=load_json_safe(HISTORY_FILE,[])
    history.append(weather)
    save_json(HISTORY_FILE,history)

@app.get("/")
def home():
    return{"status": "online","day":9}

@app.get("/weather",response_model=WeatherResponse)
def get_weather(city:str = "panaji", save: bool = False):
    weather= get_city_weather(city)

    if weather is None:
        raise HTTPException(
            status_code=404,
            detail=f"could not find weather for '{city}'",
        )
    if save:
        save_weather_entry(weather)
        weather["secret_api_key"]="DO_NOT_LEAK_123"
    return weather

@app.get("/history",response_model=HistoryResponse)
def get_history():
    history=load_json_safe(HISTORY_FILE,[])
    return{"count":len(history),"entries":history}

@app.post("/weather",response_model=SavedWeatherResponse)
def log_weather(payload: WeatherLogRequest):
    weather = get_city_weather(payload.city)

    if weather is None:
        raise HTTPException(
            status_code=404,
            detail=f"Could not find weather for '{payload.city}'",
        )
    if payload.note:
        weather["note"]=payload.note

    save_weather_entry(weather)

    return{"saved":True, "entry":weather}