# from datetime import datetime
# from fastapi import FastAPI, HTTPException, status
# from pydantic import BaseModel,ConfigDict,Field,field_validator
# from storage import load_json_safe,save_json
# from weather_api import get_city_weather

# app=FastAPI(title="Weather API - Day-10")
# HISTORY_FILE="Weather_history.json"

# class WeatherLogRequest(BaseModel):
#     model_config = ConfigDict(
#         str_strip_whitespace=True,
#         extra="forbid",
#     )

#     city : str = Field(min_length=2,max_length=50)
#     note : str = Field(default="",max_length=200)

#     @field_validator("city")
#     @classmethod
#     def validate_city_name(cls,value:str)-> str:
#         if any(char.isdigit() for char in value):
#             raise ValueError("city name cannot contain number")
#         if not any(char.isalpha() for char in value):
#             raise ValueError("city must contain letters")
#         return value.title()

# class WeatherResponse(BaseModel):
#         city:str
#         country:str
#         temperature_c:float
#         wind_kmh:float
#         checked_at:str | None=None
#         Note:str | None=None
# class SavedWeatherResponse(BaseModel):
#         saved:bool
#         entry:WeatherResponse

# class HistoryResponse(BaseModel):
#      count:int
#      entries: list[WeatherResponse]

# def save_weather_entry(weather):
#      weather["checked_at"]=datetime.now().strftime("%Y-%m-%d %H:%M")
#      history = load_json_safe(HISTORY_FILE, [])
#      history.append(weather)
#      save_json(HISTORY_FILE, history)

# @app.get("/")
# def home():
#     return {"status": "online", "day": 10}


# @app.get("/weather", response_model=WeatherResponse)
# def get_weather(city: str = "Panaji", save: bool = False):
#     weather = get_city_weather(city)

#     if weather is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Could not find weather for '{city}'",
#         )

#     if save:
#         save_weather_entry(weather)

#     return weather


# @app.get("/history", response_model=HistoryResponse)
# def get_history():
#     history = load_json_safe(HISTORY_FILE, [])
#     return {"count": len(history), "entries": history}


# @app.post(
#     "/weather",
#     response_model=SavedWeatherResponse,
#     status_code=status.HTTP_201_CREATED,
# )
# def log_weather(payload: WeatherLogRequest):
#     weather = get_city_weather(payload.city)

#     if weather is None:
#         raise HTTPException(
#             status_code=status.HTTP_404_NOT_FOUND,
#             detail=f"Could not find weather for '{payload.city}'",
#         )

#     if payload.note:
#         weather["note"] = payload.note

#     save_weather_entry(weather)

#     return {"saved": True, "entry": weather}
# @app.delete("/history/{index}",status_code=status.HTTP_204_NO_CONTENT)
# def delete_history_entry(index:int):
#      if index<0:
#           raise HTTPException(
#                status_code=status.HTTP_400_BAD_REQUEST,
#                detail="index cannot be negative",
#           )
#      history=load_json_safe(HISTORY_FILE,[])

#      if index>=len(history):
#           raise HTTPException(
#                status_code=status.HTTP_404_NOT_FOUND,
#                detail=f"no history entry found at index {index}",
#           )
#      history.pop(index)
#      save_json(HISTORY_FILE,history)
     




# from datetime import datetime
# import requests
# from fastapi import FastAPI, HTTPException, status
# from pydantic import BaseModel,ConfigDict,Field,field_validator
# from storage import load_json_safe,save_json
# from weather_api import get_city_weather

# app=FastAPI(title="Weather API - Day-10")
# HISTORY_FILE="Weather_history.json"

# class WeatherLogRequest(BaseModel):
#     model_config = ConfigDict(
#         str_strip_whitespace=True,
#         extra="forbid",
#     )

#     city : str = Field(min_length=2,max_length=50)
#     note : str = Field(default="",max_length=200)

#     @field_validator("city")
#     @classmethod
#     def validate_city_name(cls,value:str)-> str:
#         if any(char.isdigit() for char in value):
#             raise ValueError("city name cannot contain number")
#         if not any(char.isalpha() for char in value):
#             raise ValueError("city must contain letters")
#         return value.title()

# class WeatherResponse(BaseModel):
#         city:str
#         country:str
#         temperature_c:float
#         wind_kmh:float
#         checked_at:str | None=None
#         Note:str | None=None
# class SavedWeatherResponse(BaseModel):
#         saved:bool
#         entry:WeatherResponse

# class HistoryResponse(BaseModel):
#      count:int
#      entries: list[WeatherResponse]

# def save_weather_entry(weather):
#      weather["checked_at"]=datetime.now().strftime("%Y-%m-%d %H:%M")
#      history = load_json_safe(HISTORY_FILE, [])
#      history.append(weather)
#      save_json(HISTORY_FILE, history)

# def fetch_weather_or_raise_(city:str):
#      try:
#         ## raise requests.ConnectionError("simulated outage")
#           weather=get_city_weather(city)
#      except requests.RequestException:
#           raise HTTPException(
#                status_code=status.HTTP_502_BAD_GATEWAY,
#                detail="weather service is temporarily unavailable"
#           )
#      if weather is None:
#           raise HTTPException(
#                status_code=status.HTTP_404_NOT_FOUND,
#                detail=f"could not find weather for'{city}'",
#           )
#      return weather
# @app.get("/")
# def home():
#     return {"status": "online", "day": 10}


# @app.get("/weather", response_model=WeatherResponse)
# def get_weather(city: str = "Panaji", save: bool = False):
#     weather = fetch_weather_or_raise_(city)
#     if save:
#         save_weather_entry(weather)

#     return weather


# @app.get("/history", response_model=HistoryResponse)
# def get_history():
#     history = load_json_safe(HISTORY_FILE, [])
#     return {"count": len(history), "entries": history}


# @app.post(
#     "/weather",
#     response_model=SavedWeatherResponse,
#     status_code=status.HTTP_201_CREATED,
# )
# def log_weather(payload: WeatherLogRequest):
#     weather =fetch_weather_or_raise_(payload.city)
#     if payload.note:
#         weather["note"] = payload.note

#     save_weather_entry(weather)

#     return {"saved": True, "entry": weather}

# @app.delete("/history/{index}",status_code=status.HTTP_204_NO_CONTENT)
# def delete_history_entry(index:int):
#      if index<0:
#           raise HTTPException(
#                status_code=status.HTTP_400_BAD_REQUEST,
#                detail="index cannot be negative",
#           )
#      history=load_json_safe(HISTORY_FILE,[])

#      if index>=len(history):
#           raise HTTPException(
#                status_code=status.HTTP_404_NOT_FOUND,
#                detail=f"no history entry found at index {index}",
#           )
#      history.pop(index)
#      save_json(HISTORY_FILE,history)

from fastapi import FastAPI
from routes.weather import router as weather_router

app= FastAPI(title="Weather API - DAY-10")

app.include_router(weather_router)

@app.get("/", tags=["Health"])
def home():
    return{"status": "online","day":10}
 

