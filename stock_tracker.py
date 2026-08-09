# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 170,
    "MSFT": 420,
    "AMZN": 190,
    "META": 500
}

portfolio = {}
total_investment = 0

print("=" * 40)
print("       STOCK PORTFOLIO TRACKER")
print("=" * 40)

print("\nAvailable Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

print("\nEnter your stock details.")
print("Type 'done' when you are finished.\n")

while True:
    stock = input("Enter stock symbol: ").upper()

    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("❌ Stock not available. Please choose from the list.")
        continue

    try:
        quantity = int(input(f"Enter quantity of {stock}: "))

        if quantity <= 0:
            print("❌ Quantity must be greater than 0.")
            continue

        investment = stock_prices[stock] * quantity

        portfolio[stock] = portfolio.get(stock, 0) + quantity
        total_investment += investment

        print(f"✅ Added {quantity} shares of {stock}")
        print(f"   Investment: ${investment}\n")

    except ValueError:
        print("❌ Please enter a valid quantity.\n")


# Display portfolio
print("\n" + "=" * 40)
print("          YOUR PORTFOLIO")
print("=" * 40)

for stock, quantity in portfolio.items():
    value = stock_prices[stock] * quantity
    print(f"{stock}: {quantity} shares × ${stock_prices[stock]} = ${value}")

print("-" * 40)
print(f"TOTAL INVESTMENT: ${total_investment}")
print("=" * 40)


# Save portfolio to text file
with open("portfolio.txt", "w") as file:
    file.write("STOCK PORTFOLIO TRACKER\n")
    file.write("=" * 40 + "\n\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(
            f"{stock}: {quantity} shares × "
            f"${stock_prices[stock]} = ${value}\n"
        )

    file.write("\n" + "=" * 40 + "\n")
    file.write(f"TOTAL INVESTMENT: ${total_investment}\n")

print("\n📁 Portfolio saved successfully to portfolio.txt")