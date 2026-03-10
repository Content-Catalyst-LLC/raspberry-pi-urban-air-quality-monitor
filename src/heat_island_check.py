import requests

def get_regional_temperature():
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": 38.6,
        "longitude": -90.2,
        "current_weather": True
    }

    response = requests.get(url, params=params)
    data = response.json()
    return data["current_weather"]["temperature"]

if __name__ == "__main__":
    regional_temp = get_regional_temperature()
    print("Regional Temperature:", regional_temp)
