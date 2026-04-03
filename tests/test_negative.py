import pytest
from data.test_data import INVALID_AREAS, INVALID_COORDINATES


@pytest.mark.regression
@pytest.mark.parametrize("lat, lon", INVALID_COORDINATES)
def test_invalid_coordinates_return_client_error(client, lat, lon):
    """
    Verify that invalid coordinates return a client-side error response.
    """
    response = client.get_point_data(lat, lon)

    assert response.status_code in [400, 404, 422]


def test_invalid_endpoint_returns_404(client):
    """
    Verify that a non-existing endpoint returns HTTP 404.
    """
    response = client.get_invalid_endpoint()

    assert response.status_code == 404


@pytest.mark.parametrize("area", INVALID_AREAS)
def test_invalid_area_filter_does_not_break_api(client, area):
    """
    Verify that an invalid area filter does not break the API.
    If the API returns 200, response structure must still be valid.
    """
    response = client.get_active_alerts(params={"area": area})

    assert response.status_code in [200, 400, 404]

    if response.status_code == 200:
        body = response.json()
        assert "features" in body
        assert isinstance(body["features"], list)
