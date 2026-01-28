"""Protocol definitions for the Weather API."""

from __future__ import annotations

from typing import Protocol

from ..models.weather import CityInfo, WeatherReading


class WeatherRepository(Protocol):
    """Repository interface for retrieving weather data."""

    async def list_cities(self) -> list[CityInfo]:
        """Return all cities available in the repository."""

    async def get_current_weather(self, city: str, country: str | None) -> WeatherReading:
        """Return current weather for a city and optional country."""
