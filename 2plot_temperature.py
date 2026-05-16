import csv
import matplotlib.pyplot as plt

times = []
temps = []

with open("temperature_data.csv", "r") as file:
    reader = csv.reader(file)
    for row in reader:
        times.append(row[0])
        temps.append(float(row[1]))

plt.plot(times, temps)
plt.xlabel("Time")
plt.ylabel("Temperature")
plt.title("Temperature Sensor Data")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()