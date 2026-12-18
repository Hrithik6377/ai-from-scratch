from datetime import datetime
import requests
from fastapi import APIRouter, HTTPException, status
from schemas import (
    HistoryResponse,
    SavedWeatherResponse,
    WeatherLogRequest,
    WeatherResponse,
)
from storage import load_json_safe, save_json
from weather_api import get_city_weather

router = APIRouter(tags=["Weather"])
HISTORY_FILE = "weather_history.json"


def save_weather_entry(weather):
    weather["checked_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
    history = load_json_safe(HISTORY_FILE, [])
    history.append(weather)
    save_json(HISTORY_FILE, history)


def fetch_weather_or_raise(city: str):
    try:
        weather = get_city_weather(city)
    except requests.RequestException:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Weather service is temporarily unavailable. Please try again later.",
        )

    if weather is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Could not find weather for '{city}'",
        )

    return weather


@router.get("/weather", response_model=WeatherResponse)
def get_weather(city: str = "Panaji", save: bool = False):
    weather = fetch_weather_or_raise(city)

    if save:
        save_weather_entry(weather)

    return weather


@router.get("/history", response_model=HistoryResponse)
def get_history():
    history = load_json_safe(HISTORY_FILE, [])
    return {"count": len(history), "entries": history}


@router.post(
    "/weather",
    response_model=SavedWeatherResponse,
    status_code=status.HTTP_201_CREATED,
)
def log_weather(payload: WeatherLogRequest):
    weather = fetch_weather_or_raise(payload.city)

    if payload.note:
        weather["note"] = payload.note

    save_weather_entry(weather)

    return {"saved": True, "entry": weather}


@router.delete("/history/{index}", status_code=status.HTTP_204_NO_CONTENT)
def delete_history_entry(index: int):
    if index < 0:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Index cannot be negative",
        )

    history = load_json_safe(HISTORY_FILE, [])

    if index >= len(history):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"No history entry found at index {index}",
        )

    history.pop(index)
    save_json(HISTORY_FILE, history)