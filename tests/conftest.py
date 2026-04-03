import pytest
from src.api.weather_client import WeatherClient


@pytest.fixture
def client():
    return WeatherClient()
