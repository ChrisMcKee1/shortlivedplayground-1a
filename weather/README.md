# Weather API (Mock Data)

A small FastAPI service that serves mock weather observations.

## Endpoints

- GET /health
  - Returns a simple health check response.
- GET /weather/cities
  - Lists available cities in the mock dataset.
- GET /weather/current?city=Seattle&country=US
  - Returns the current weather for a city. If `country` is omitted, the
    first city match is returned.

## Local Development

1. Create and activate a virtual environment.
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Run the server:
   - `uvicorn src.main:app --reload --port 8000`

Open the interactive docs at [http://localhost:8000/docs](http://localhost:8000/docs).
