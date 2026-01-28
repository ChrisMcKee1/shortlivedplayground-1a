"""FastAPI application for mock weather data."""

from __future__ import annotations

from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query, status

from .core.exceptions import WeatherNotFoundError
from .infrastructure.mock_repository import MockWeatherRepository
from .models.weather import CityInfo, WeatherReading
from .services.weather_service import WeatherService


def create_app() -> FastAPI:
    """Create the FastAPI application instance."""
    app = FastAPI(
        title="Weather API",
        description="FastAPI service serving mock weather observations.",
        version="0.1.0",
    )

    repository = MockWeatherRepository()
    service = WeatherService(repository=repository)

    def get_service() -> WeatherService:
        """Provide the weather service dependency."""
        return service

    @app.get("/health", tags=["health"])
    async def health() -> dict[str, str]:
        """Return a basic health check response."""
        return {"status": "ok"}

    @app.get("/weather/cities", response_model=list[CityInfo], tags=["weather"])
    async def list_cities(
        weather_service: WeatherService = Depends(get_service),
    ) -> list[CityInfo]:
        """List cities available in the mock dataset."""
        return await weather_service.list_cities()

    @app.get("/weather/current", response_model=WeatherReading, tags=["weather"])
    async def get_current_weather(
        city: Annotated[str, Query(min_length=1, max_length=80)],
        country: Annotated[str | None, Query(min_length=2, max_length=2)] = None,
        weather_service: WeatherService = Depends(get_service),
    ) -> WeatherReading:
        """Return the current weather for a city."""
        try:
            return await weather_service.get_current_weather(city=city, country=country)
        except WeatherNotFoundError as exc:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=str(exc),
            ) from exc

    return app


app = create_app()
