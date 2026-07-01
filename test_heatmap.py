import os
import requests
from dotenv import load_dotenv
import sys

# 1. Load environment variables
load_dotenv()
API_KEY = os.getenv("API_KEY")

# 2. Early validation
if not API_KEY:
    print("Error: API_KEY not found in environment variables.")
    sys.exit(1)

def get_heatmap_data():
    url = "https://api.fortyguard.com/v1/heatmap"
    
    headers = {
        "api-key": API_KEY,
        "Content-Type": "application/json"
    }

    # Structure payload as a constant or configuration object
    payload = {
        "polygon_aoi": {
            "type": "FeatureCollection",
            "features": [{
                "type": "Feature",
                "properties": {},
                "geometry": {
                    "type": "Polygon",
                    "coordinates": [[
                        [-74.0170, 40.7050],
                        [-74.0030, 40.7050],
                        [-74.0030, 40.7180],
                        [-74.0170, 40.7180],
                        [-74.0170, 40.7050]
                    ]]
                }
            }]
        },
        "date_time": {
            "start_date": "2025-07-15",
            "start_time": "14:00",
            "filter_type": 1
        },
        "granularity": 80
    }

    try:
        # 3. Add a timeout for safety
        response = requests.post(url, headers=headers, json=payload, timeout=30)
        
        # 4. Raise an exception for HTTP errors (4xx or 5xx)
        response.raise_for_status()
        
        # 5. Return parsed JSON
        return response.json()
        
    except requests.exceptions.HTTPError as http_err:
        print(f"HTTP error occurred: {http_err}")
        print(f"Response: {response.text}")
    except Exception as err:
        print(f"An error occurred: {err}")
    return None

if __name__ == "__main__":
    data = get_heatmap_data()
    if data:
        print("Success! Data retrieved.")
        # Process your data here