h, w = map(int, input().split())

bmi = w / (h / 100) ** 2

print(f"{int(bmi)}")

if bmi >= 25:
    print("Obesity")