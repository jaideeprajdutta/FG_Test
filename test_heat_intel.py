import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

response = requests.post(
    "https://api.fortyguard.com/v1/heat_intelligence",
    headers={
        "api-key": API_KEY,
        "Content-Type": "application/json"
    },
    json={
        "latitude": 40.7128,
        "longitude": -74.0060,
        "temperature": 32.5,
        "date": "2024-07-15",
        "analysis": ["environmental"]
    }
)

print(response.status_code)
print(response.text)