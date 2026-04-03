import pytest
from jsonschema import validate
from data.test_data import VALID_COORDINATES
from src.schemas.point_schema import point_schema


@pytest.mark.smoke
@pytest.mark.parametrize("lat, lon", VALID_COORDINATES)
def test_get_point_data_returns_200(client, lat, lon):
    """
    Verify that point data endpoint returns HTTP 200
    and response content type is JSON.
    """
    response = client.get_point_data(lat, lon)

    assert response.status_code == 200
    assert "application" in response.headers.get("Content-Type", "")


@pytest.mark.parametrize("lat, lon", VALID_COORDINATES)
def test_get_point_data_contains_forecast_url(client, lat, lon):
    """
    Verify that the response contains 'properties' and 'forecast' URL,
    and that forecast is a string.
    """
    response = client.get_point_data(lat, lon)

    assert response.status_code == 200
    body = response.json()

    assert "properties" in body
    assert "forecast" in body["properties"]
    assert isinstance(body["properties"]["forecast"], str)


@pytest.mark.parametrize("lat, lon", VALID_COORDINATES)
def test_get_point_data_matches_schema(client, lat, lon):
    """
    Validate that point data response matches expected JSON schema.
    """
    response = client.get_point_data(lat, lon)

    assert response.status_code == 200
    body = response.json()

    validate(instance=body, schema=point_schema)
