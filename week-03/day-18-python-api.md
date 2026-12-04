# Day 18 - Python and APIs

## What is an API?
A way for one program to request data from another program over HTTP. Responses are usually JSON.
Every AWS action (console, CLI, boto3) is an API call.

## Parts of a request
| Part | Example |
|---|---|
| Method | `GET` (read), `POST` (send) |
| Endpoint | `https://api.open-meteo.com/v1/forecast` |
| Query parameters | `?latitude=40.71&longitude=-74.01` |
| Status code | `200`, `404`, `500` |
| Body | JSON data |

## Test with curl
```bash
curl -s "https://api.open-meteo.com/v1/forecast?latitude=40.71&longitude=-74.01&current=temperature_2m"
```

## requests library
```python
import requests

response = requests.get(url, params={"latitude": 40.71}, timeout=10)
response.raise_for_status()
data = response.json()
```

| Code | Purpose |
|---|---|
| `params={...}` | Builds the query string |
| `timeout=10` | Stop waiting after 10 seconds |
| `response.status_code` | HTTP status code |
| `response.json()` | JSON body to Python dict |
| `response.raise_for_status()` | Error on 4xx / 5xx |

## Error handling
```python
try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
except requests.exceptions.RequestException as error:
    print(f"API call failed: {error}")
```

## Security
Never commit API keys. Use environment variables or a secrets manager.

## Hands-on
- `scripts/weather_api.py` - calls the Open-Meteo API, prints current weather, saves `data/weather.json`
- Tested error handling with a wrong endpoint (404)
- Delivered through a branch and a pull request
