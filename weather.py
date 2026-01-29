import random

n = int(input("Enter number of days: "))

for i in range(n):
    temp = random.randint(-10, 100)
    print(f"Day {i+1}: {temp}°C")
