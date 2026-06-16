stock_prices = {"AAPL": 180, "TSLA": 250, "MSFT": 300, "GOOG": 2800}

portfolio = {}
total_value = 0

n = int(input("Enter number of stocks: "))
for _ in range(n):
    name = input("Enter stock symbol: ").upper()
    qty = int(input("Enter quantity: "))
    if name in stock_prices:
        portfolio[name] = qty
        total_value += stock_prices[name] * qty
    else:
        print("Stock not found in price list.")

print("\nPortfolio:", portfolio)
print("Total Investment Value: $", total_value)

# Save to file
with open("portfolio.txt", "w") as f:
    f.write(f"Portfolio: {portfolio}\nTotal Value: ${total_value}")
