x = 0
y = 0
direction = "North"
while True:
    move = input("Command (W/A/S/D or Q to quit): ").lower()
    if move == 'w':
        y += 1
        direction = "North"
    elif move == 'a':
        x -= 1
        direction = "West"
    elif move == 's':
        y -= 1
        direction = "South"
    elif move == 'd':
        x += 1
        direction = "East"
    elif move == 'q':
        print("Robot stopped")
        break
    else:
        print("Invalid command")
        continue
    print(f"Position: ({x}, {y})")
    print(f"Facing: {direction}")
    if x > 10 or x < -10 or y > 10 or y < -10:
        print("Wall hit")