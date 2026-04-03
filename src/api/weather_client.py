from src.api.base_client import BaseClient


class WeatherClient(BaseClient):
    """
    Client for interacting with Weather API endpoints.

    Provides high-level methods for alerts, points, and negative scenarios.
    """

    def get_active_alerts(self, params=None):
        """
        Get active weather alerts.

        :param params: Optional query parameters (e.g., {"area": "CA"})
        :return: Response object
        """
        return self.get("/alerts/active", params=params)

    def get_point_data(self, lat, lon):
        """
        Get point data by latitude and longitude.

        :param lat: Latitude value (float)
        :param lon: Longitude value (float)
        :return: Response object
        """
        return self.get(f"/points/{lat},{lon}")

    def get_invalid_endpoint(self):
        """
        Get point data by latitude and longitude.

        :param lat: Latitude value (float)
        :param lon: Longitude value (float)
        :return: Response object
        """
        return self.get("/alerts/abracadabra")
