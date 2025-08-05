import csv
from collections import defaultdict as dd
import matplotlib.pyplot as plt
from datetime import datetime

filename = "weatherlogs.csv"

def visualizeWeather():
    dates = []
    temps = []
    conditions = dd(int)

    with open(filename, "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            try:
                date = datetime.strptime(row["Date"], "%Y-%m-%d")
                temp = float(row["Temperature (°C)"]) 
                condition = row["Condition"]

                dates.append(date)
                temps.append(temp)
                conditions[condition] += 1
            except:
                continue

    if not dates or not temps:
        print("no data is available")
        return

    # Temperature over time plot
    plt.figure(figsize=(10, 7))
    plt.plot(dates, temps, marker='o')
    plt.title("temperature over time")
    plt.xlabel("Date")
    plt.ylabel("temperature")
    plt.tight_layout()
    plt.grid(True)
    plt.savefig("temperature_plot.png")  

    # Condition frequency bar chart
    plt.figure(figsize=(7, 5))
    plt.bar(conditions.keys(), conditions.values(), color='skyblue')
    plt.xlabel("condition")
    plt.ylabel("days")
    plt.tight_layout()
    plt.savefig("condition_plot.png")  

visualizeWeather()
