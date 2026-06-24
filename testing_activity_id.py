import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("API_KEY")

activity_id = "21e0986e-0545-4e81-9286-2674d1558011"

response = requests.get(
    f"https://api.fortyguard.com/v1/status/{activity_id}",
    headers={
        "api-key": API_KEY
    }
)

print("API Key Loaded:", API_KEY)
print("Activity ID:", activity_id)
print("Status:", response.status_code)
print("Content-Type:", response.headers.get("content-type"))

content_type = response.headers.get("content-type", "")

if "application/pdf" in content_type:
    with open("heat_intelligence_report.pdf", "wb") as f:
        f.write(response.content)

    print("PDF saved successfully!")
else:
    print(response.text)