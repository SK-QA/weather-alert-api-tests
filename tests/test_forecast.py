from jsonschema import validate
from src.schemas.forecast_schema import forecast_schema


def test_forecast_chain_returns_periods(client):
    """
    Verify that the forecast chain works correctly:
    point data returns a forecast URL, and forecast response
    contains a non-empty list of periods.
    """
    lat = 39.7456
    lon = -97.0892

    point_response = client.get_point_data(lat, lon)
    assert point_response.status_code == 200

    point_body = point_response.json()
    forecast_url = point_body["properties"]["forecast"]

    forecast_response = client.get_by_url(forecast_url)
    assert forecast_response.status_code == 200

    forecast_body = forecast_response.json()

    assert "properties" in forecast_body
    assert "periods" in forecast_body["properties"]
    assert isinstance(forecast_body["properties"]["periods"], list)
    assert len(forecast_body["properties"]["periods"]) > 0


def test_forecast_first_period_contains_required_fields(client):
    """
    Verify that the first forecast period contains
    key required fields.
    """
    lat = 39.7456
    lon = -97.0892

    point_response = client.get_point_data(lat, lon)
    assert point_response.status_code == 200

    forecast_url = point_response.json()["properties"]["forecast"]

    forecast_response = client.get_by_url(forecast_url)
    assert forecast_response.status_code == 200

    forecast_body = forecast_response.json()
    first_period = forecast_body["properties"]["periods"][0]

    assert "name" in first_period
    assert "temperature" in first_period
    assert "windSpeed" in first_period


def test_forecast_matches_schema(client):
    """
    Validate that the forecast response matches
    the expected JSON schema.
    """
    lat = 39.7456
    lon = -97.0892

    point_response = client.get_point_data(lat, lon)
    assert point_response.status_code == 200

    forecast_url = point_response.json()["properties"]["forecast"]

    forecast_response = client.get_by_url(forecast_url)
    assert forecast_response.status_code == 200

    forecast_body = forecast_response.json()

    validate(instance=forecast_body, schema=forecast_schema)
