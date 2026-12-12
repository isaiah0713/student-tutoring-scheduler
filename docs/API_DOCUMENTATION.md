# API Documentation — Open-Meteo

The educational application uses public Open-Meteo endpoints; no API key is required.

## Geocoding
Endpoint: https://geocoding-api.open-meteo.com/v1/search
Parameters: name, count, language, format. Converts the city into coordinates.

## Forecast
Endpoint: https://api.open-meteo.com/v1/forecast
Parameters: latitude, longitude, current, daily, timezone. The app uses current temperature and precipitation plus daily high/low and maximum precipitation probability.

## Local application endpoint
GET /api/weather?city=Augusta%2C%20Georgia
Success returns location, current conditions, daily forecast, and a session-planning tip. Errors: 400 empty city, 404 unknown location, 502 external service unavailable.

## Meaningful functionality
Forecast information helps users decide whether an outdoor or travel-dependent session is suitable. Documentation: https://open-meteo.com/en/docs
