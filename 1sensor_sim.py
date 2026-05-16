import random, csv, datetime, time


with open("temperature_data.csv", "a", newline="") as file:
    writer = csv.writer(file)
    for _ in range(50):
        current_time = time.strftime("%d-%m-%Y %H:%M:%S")
        temp = random.gauss(25, 30)
        writer.writerow([current_time, round(temp, 2)])
        print(f"Time: {current_time} | Temp: {temp}°C")
        time.sleep(0.2)