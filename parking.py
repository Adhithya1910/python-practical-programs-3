h = int(input("Enter parking hours: "))
if h <= 2:
    fee = h * 30
elif h <= 5:
    fee = 60 + (h - 2) * 50
else:
    fee = 210 + (h - 5) * 40

print("Parking Fee =", fee)
