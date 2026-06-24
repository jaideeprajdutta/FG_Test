import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

activity_id = "74384196-0bc0-426b-9bac-e160649b0672"

response = requests.get(
    f"https://api.fortyguard.com/v1/status/{activity_id}",
    headers={
        "api-key": API_KEY
    }
)

print("API Key Loaded:", API_KEY)
print("Activity ID:", activity_id)
print("Status:", response.status_code)
print("Response:", response.text)