import pytest


def test_alerts_response_features_can_be_empty_but_must_be_a_list(client):
    """
    Verify that alerts response keeps valid structure
    even for an uncommon area value.
    """
    response = client.get_active_alerts(params={"area": "ZZ"})

    assert response.status_code in [200, 400, 404]

    if response.status_code == 200:
        body = response.json()
        assert "features" in body
        assert isinstance(body["features"], list)


@pytest.mark.regression
def test_point_data_with_high_precision_coordinates(client):
    """
    Verify that the points endpoint handles high precision coordinates
    and returns valid point data when response is successful.
    """
    response = client.get_point_data(39.7456001, -97.0092001)

    assert response.status_code in [200, 404]

    if response.status_code == 200:
        body = response.json()
        assert "properties" in body
        assert "forecast" in body["properties"]
        assert isinstance(body["properties"]["forecast"], str)
