"""Business logic for weather data."""

from __future__ import annotations

from ..core.interfaces import WeatherRepository
from ..models.weather import CityInfo, WeatherReading


class WeatherService:
    """Provides weather data operations."""

    def __init__(self, repository: WeatherRepository) -> None:
        """Initialize the service with a repository dependency."""
        self._repository = repository

    async def list_cities(self) -> list[CityInfo]:
        """Return the list of available cities."""
        return await self._repository.list_cities()

    async def get_current_weather(self, city: str, country: str | None) -> WeatherReading:
        """Return the current weather for a given city."""
        if not city.strip():
            raise ValueError("city must not be empty")
        return await self._repository.get_current_weather(city=city, country=country)
