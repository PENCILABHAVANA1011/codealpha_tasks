# Stock Portfolio Tracker

# Dictionary containing stock prices
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 300,
    "MSFT": 220
}

print("📈 Stock Portfolio Tracker")
print("\nAvailable Stocks:")

# Display available stocks
for stock, price in stocks.items():
    print(f"{stock} : ₹{price}")

total_investment = 0

while True:
    stock_name = input("\nEnter stock name (or 'DONE' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name in stocks:
        try:
            quantity = int(input("Enter quantity: "))
            investment = stocks[stock_name] * quantity
            total_investment += investment

            print(f"{stock_name} x {quantity} = ₹{investment}")

        except ValueError:
            print("❌ Please enter a valid quantity.")
    else:
        print("❌ Stock not found! Please choose from the available stocks.")

# Display total investment
print("\n💰 Total Investment Value = ₹", total_investment)

# Save result to a text file
with open("portfolio.txt", "w", encoding="utf-8") as file:
    file.write("📈 Stock Portfolio Tracker\n\n")
    file.write(f"Total Investment Value = ₹{total_investment}")

print("✅ Result saved successfully in 'portfolio.txt'")