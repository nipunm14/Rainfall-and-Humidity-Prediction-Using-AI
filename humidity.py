import requests
import pandas as pd

# Jaipur coordinates
latitude = 26.9167
longitude = 75.8167
timezone = "Asia/Kolkata"

# Set the date range for 2024
start_date = "2024-01-01"
end_date = "2024-12-31"

# Construct the API URL
url = f"""
https://archive-api.open-meteo.com/v1/archive?
latitude={latitude}&longitude={longitude}
&daily=relative_humidity_2m_max,relative_humidity_2m_min
&start_date={start_date}&end_date={end_date}
&timezone={timezone}
""".replace("\n", "")

# Send the request
response = requests.get(url)

# Parse and store the data
if response.status_code == 200:
    data = response.json()
    dates = data['daily']['time']
    humidity_max = data['daily']['relative_humidity_2m_max']
    humidity_min = data['daily']['relative_humidity_2m_min']

    # Create a DataFrame
    df = pd.DataFrame({
        'Date': dates,
        'Humidity_Max': humidity_max,
        'Humidity_Min': humidity_min,
        'Humidity_Avg': [(max_ + min_) / 2 for max_, min_ in zip(humidity_max, humidity_min)]
    })

    print("✅ Successfully fetched humidity data for 2024!")
    print(df.head())

else:
    print("❌ Error fetching data:", response.status_code)

df.to_csv("jaipur_humidity_2024.csv", index=False)