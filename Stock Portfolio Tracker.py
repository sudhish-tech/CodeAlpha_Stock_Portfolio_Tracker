# Stock Portfolio Tracker

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 150
}

total_investment = 0

print("Available Stocks:")
for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

num = int(input("\nHow many different stocks do you want to enter? "))

portfolio = {}

for i in range(num):
    stock = input("\nEnter Stock Name: ").upper()

    if stock in stock_prices:
        quantity = int(input("Enter Quantity: "))
        portfolio[stock] = quantity
        total_investment += stock_prices[stock] * quantity
    else:
        print("Stock not found!")

print("\n----- Portfolio Summary -----")

for stock, quantity in portfolio.items():
    price = stock_prices[stock]
    value = price * quantity
    print(f"{stock} - Quantity: {quantity}, Price: ${price}, Value: ${value}")

print(f"\nTotal Investment Value = ${total_investment}")

# Save result to a text file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("-----------------------\n")

    for stock, quantity in portfolio.items():
        value = stock_prices[stock] * quantity
        file.write(f"{stock} - Quantity: {quantity}, Value: ${value}\n")

    file.write(f"\nTotal Investment Value = ${total_investment}")

print("\nPortfolio saved successfully in portfolio.txt")