"""Mock repository implementation for weather data."""

from __future__ import annotations

from datetime import datetime, timezone
from typing import Sequence

from ..core.exceptions import WeatherNotFoundError
from ..core.interfaces import WeatherRepository
from ..models.weather import CityInfo, WeatherReading


class MockWeatherRepository(WeatherRepository):
    """In-memory repository with fixed weather data."""

    def __init__(self, seed_data: Sequence[WeatherReading] | None = None) -> None:
        """Initialize the repository with optional seed data."""
        self._data = tuple(seed_data) if seed_data is not None else _default_data()

    async def list_cities(self) -> list[CityInfo]:
        """Return available cities from the mock dataset."""
        return [CityInfo(city=item.city, country=item.country) for item in self._data]

    async def get_current_weather(self, city: str, country: str | None) -> WeatherReading:
        """Return the current weather observation for a city."""
        normalized_city = city.strip().lower()
        normalized_country = country.strip().upper() if country else None
        for item in self._data:
            if item.city.lower() == normalized_city and (
                normalized_country is None or item.country.upper() == normalized_country
            ):
                return item
        raise WeatherNotFoundError(_not_found_message(city=city, country=country))


def _not_found_message(city: str, country: str | None) -> str:
    """Build a friendly not-found message."""
    if country:
        return f"No weather data for {city}, {country}."
    return f"No weather data for {city}."


def _default_data() -> tuple[WeatherReading, ...]:
    """Return default mock data."""
    return (
        WeatherReading(
            city="Austin",
            country="US",
            temperature_c=18.9,
            condition="Partly Cloudy",
            observed_at=datetime(2026, 1, 28, 13, 0, tzinfo=timezone.utc),
            source="mock",
        ),
        WeatherReading(
            city="Richmond",
            country="US",
            temperature_c=6.7,
            condition="Overcast",
            observed_at=datetime(2026, 1, 28, 13, 15, tzinfo=timezone.utc),
            source="mock",
        ),
    )
