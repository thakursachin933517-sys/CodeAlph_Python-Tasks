# Stock Investment Tracker by Sachin (CodeAlpha Internship)

STOCK_DATA = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320,
    "AMZN": 130,
}

print("=== My Stock Tracker ===")
print("Symbols you can use:", list(STOCK_DATA.keys()))

my_stocks = {}
total_value = 0

while True:
    s = input("Enter stock (or 'stop'): ").upper()
    if s == "STOP":
        break
    if s not in STOCK_DATA:
        print("Symbol not found, try again.")
        continue

    qty = int(input(f"Quantity of {s}: "))
    my_stocks[s] = my_stocks.get(s, 0) + qty

print("\n--- Portfolio Summary ---")
for s, qty in my_stocks.items():
    price = STOCK_DATA[s]
    val = price * qty
    total_value += val
    print(f"{s}: {qty} × {price} = {val}")

print("Total Portfolio Value =", total_value)
