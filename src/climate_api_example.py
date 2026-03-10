import requests

API_TOKEN = "YOUR_NOAA_API_KEY"

url = "https://www.ncdc.noaa.gov/cdo-web/api/v2/datasets"

headers = {
    "token": API_TOKEN
}

response = requests.get(url, headers=headers)

if response.status_code == 200:
    data = response.json()
    for dataset in data.get("results", []):
        print(dataset["name"])
else:
    print("Error retrieving NOAA data:", response.status_code)
