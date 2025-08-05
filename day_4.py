import requests
import os
import csv
from datetime import datetime

filename = "weatherlogs.csv"
api_key = "098f81bccfc7491e9f2143823252107"   # <-- Yahan apna actual WeatherAPI key daalna
city = "Hyderabad"

# Step 1: Create CSV file with header if it doesn't exist
if not os.path.exists(filename):
    with open(filename, "w", newline='', encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Date", "City", "Temperature (°C)", "Condition"])

# Step 2: Define function to log weather
def logWeather():
    city = input("Enter your city name: ").strip()
    date = datetime.now().strftime("%Y-%m-%d")

    # Check if entry already exists
    if os.path.exists(filename):
        with open(filename, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row["Date"] == date and row["City"].lower() == city.lower():
                    print("Entry for this city and date already exists.")
                    return

    # Fetch weather data from API
    try:
        url = f"https://api.weatherapi.com/v1/current.json?key={api_key}&q={city}"
        response = requests.get(url)
        data = response.json()

        if response.status_code != 200:
            print("API Error")
            return

        temp = data["current"]["temp_c"]
        condition = data["current"]["condition"]["text"]

        # Append new weather log to CSV
        with open(filename, "a", newline='', encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([date, city.title(), temp, condition])
            print(f"Logged: {temp}°C, {condition} in {city.title()} on {date}")

    except Exception as e:
        print("Failed to make API call:", e)
def viewLogs():
    with open(filename,'r',encoding="utf-8") as f:
        reader=list(csv.reader(f))
        if len(reader)<=1:
            print("no new entries")
            return
        for row in reader[1:]:
            print(f"{row[0]} :{row[1]} : {row[2]} :{row[3]}")

def main():
    while True:
        print("Real time weather logger")
        print("1.add weather log")
        print("2.view logs")
        print("3.exit")
        choice=input("choose an option: ").strip()

        match choice:
            case "1":logWeather()
            case "2":viewLogs()
            case "3":break
            case _:print("invalid choice")


if __name__=="__main__":
    main()
