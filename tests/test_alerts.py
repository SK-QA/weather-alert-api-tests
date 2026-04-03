from jsonschema import validate
from data.test_data import VALID_AREAS
from src.schemas.alerts_schema import alerts_schema


def test_get_active_alerts_returns_200(client):
    """
    Verify that the active alerts endpoint returns HTTP 200
    and response content type is JSON.
    """
    response = client.get_active_alerts()

    assert response.status_code == 200
    assert "application" in response.headers.get("Content-Type", "")


def test_active_alerts_response_contains_features(client):
    """
    Verify that the response body contains 'features' key
    and that it is a list.
    """
    response = client.get_active_alerts()

    assert response.status_code == 200
    body = response.json()

    assert "features" in body
    assert isinstance(body["features"], list)


def test_active_alerts_matches_schema(client):
    """
    Validate that the alerts response matches the expected JSON schema.
    """
    response = client.get_active_alerts()

    assert response.status_code == 200
    body = response.json()

    validate(instance=body, schema=alerts_schema)


def test_active_alerts_filtered_by_area_returns_valid_response(client):
    """
    Verify that filtering alerts by a valid area returns
    a valid response with correct structure.
    """
    response = client.get_active_alerts(params={"area": VALID_AREAS[0]})

    assert response.status_code == 200
    body = response.json()

    assert "features" in body
    assert isinstance(body["features"], list)
