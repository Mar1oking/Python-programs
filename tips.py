dollars = float(input("Bill amount: "))
percent = float(input("Tip percent: "))
tip = dollars * (percent/100)
print(f"${tip:.2f}")