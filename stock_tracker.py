stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150
}

total = 0

while True:
    name = input("Enter stock name (or 'done'): ").upper()
    
    if name == "DONE":
        break

    if name in stocks:
        qty = int(input("Enter quantity: "))
        total += stocks[name] * qty
    else:
        print("Stock not found")

print("Total Investment:", total)
