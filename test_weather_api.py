import requests
import weather_api

class FakeResponse:
    def __init__(self,payload):
        self.payload = payload

    def raise_for_status(self):
        pass

    def json(self):
        return self.payload

def test_get_city_weather_success(monkeypatch):
    def fake_get(url, *args, **kwargs):
        if "geocoding" in url:
            return FakeResponse({
                "results":[
                 {
                    "name": "panaji",
                    "country": "india",
                    "latitude": 15.49,
                    "longitude": 73.82,
                 }
                ]
            })
        return FakeResponse({
         "current":{
             "temperature_2m":30.5,
             "wind_speed_10m":12.0,
         }
        })

    monkeypatch.setattr(weather_api.requests, "get", fake_get)

    result= weather_api.get_city_weather("panaji")

    assert result is not None
    assert result["city"]=="panaji"
    assert result["country"]== "india"
    assert result["temperature_c"]==30.5
    assert result["wind_kmh"]==12.0

def test_get_city_weather_not_found(monkeypatch):
    def fake_get(url, *args, **kwargs):
        return FakeResponse({})

    monkeypatch.setattr(weather_api.requests,"get",fake_get)

    result= weather_api.get_city_weather("zzzzzz")

    assert result is None

def test_get_city_weather_network_error(monkeypatch):
    def fake_get(url,*args,**kwargs):
        raise requests.exceptions.RequestException("simulated network failure")
    monkeypatch.setattr(weather_api.requests,"get",fake_get)

    result = weather_api.get_city_weather("panaji")

    assert result is None                                              
