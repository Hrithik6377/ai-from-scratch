from pydantic import BaseModel, ConfigDict, Field, field_validator


class WeatherLogRequest(BaseModel):
    model_config = ConfigDict(
        str_strip_whitespace=True,
        extra="forbid",
    )

    city: str = Field(min_length=2, max_length=50)
    note: str = Field(default="", max_length=200)

    @field_validator("city")
    @classmethod
    def validate_city_name(cls, value: str) -> str:
        if any(char.isdigit() for char in value):
            raise ValueError("City name cannot contain numbers")
        if not any(char.isalpha() for char in value):
            raise ValueError("City name must contain letters")
        return value.title()


class WeatherResponse(BaseModel):
    city: str
    country: str
    temperature_c: float
    wind_kmh: float
    checked_at: str | None = None
    note: str | None = None


class SavedWeatherResponse(BaseModel):
    saved: bool
    entry: WeatherResponse


class HistoryResponse(BaseModel):
    count: int
    entries: list[WeatherResponse]