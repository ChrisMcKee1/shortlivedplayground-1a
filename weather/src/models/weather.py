"""Pydantic models for weather data."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field


class CityInfo(BaseModel):
    """Represents a city and country pair."""

    city: str = Field(..., min_length=1, max_length=80)
    country: str = Field(..., min_length=2, max_length=2)


class WeatherReading(BaseModel):
    """Represents a single mock weather observation."""

    city: str = Field(..., min_length=1, max_length=80)
    country: str = Field(..., min_length=2, max_length=2)
    temperature_c: float = Field(..., ge=-100, le=60)
    condition: str = Field(..., min_length=1, max_length=80)
    observed_at: datetime
    source: str = Field(..., min_length=1, max_length=40)
