import requests
from datetime import date
today = date.today()
print(today)
# Coordinates for Jaipur, India
latitude = 26.9167
longitude = 75.8167

# for check location
url = f"https://nominatim.openstreetmap.org/reverse?format=json&lat={latitude}&lon={longitude}"
# Add a User-Agent header (required by Nominatim)
headers = {
    "User-Agent": "YourAppName/1.0 (your.email@example.com)"
}
# Send the request
response = requests.get(url, headers=headers)
# Parse and display the result
if response.status_code == 200:
    data = response.json()
    location = data.get('display_name', 'Location not found')
    print("📍 Confirmed Location:", location)
else:
    print("❌ Error:", response.status_code)

# # Request all features similar to your CSV
# url = f"""
# https://api.open-meteo.com/v1/forecast?
# latitude={latitude}&longitude={longitude}
# &daily=temperature_2m_max,temperature_2m_min,
# precipitation_sum,weather_code,wind_speed_10m_max,
# wind_gusts_10m_max,wind_direction_10m_dominant
# &timezone=Asia/Kolkata
# &start_date={today}&end_date={today}
# """.replace("\n", "")



# response = requests.get(url)

# if response.status_code == 200:
#     # data = response.json()
#     # print("✅ API is working!")
#     # print("Sample Data:\n")
#     # print(data["daily"])

#     data = response.json()
#     print("✅ Today's Weather Data:")
#     for key, values in data['daily'].items():
#         print(f"{key}: {values[0]}")

# else:
#     print("❌ Error:", response.status_code)


params = {
    "latitude": latitude,
    "longitude": longitude,
    "daily": ",".join([
        "temperature_2m_max",
        "temperature_2m_min",
        "apparent_temperature_min",
        "apparent_temperature_max",
        "weather_code",
        "wind_speed_10m_max", 
        "relative_humidity_2m_max",
        "relative_humidity_2m_min",
    ]),
    "timezone": "Asia/Kolkata",
    "start_date": today,
    "end_date": today
}

response = requests.get("https://api.open-meteo.com/v1/forecast", params=params)
data = response.json()
print("✅ Today's Weather Data:")
for key, values in data['daily'].items():
    print(f"{key}: {values[0]}")