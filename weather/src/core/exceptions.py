"""Custom exceptions for the Weather API."""


class WeatherNotFoundError(Exception):
    """Raised when no weather data is available for a city."""
