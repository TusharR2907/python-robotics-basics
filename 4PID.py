target = 100
current = 0
kp = 0.1
while True:
    error = target - current
    if abs(error) < 0.01:
        print("Target reached")
        break
    correction = kp*error
    current += correction
    print(f"Current: {current:.2f}")

