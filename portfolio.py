from colorama import Fore, Style, init
import csv

# Initialize colorama
init(autoreset=True)

# Hardcoded stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 330
}

portfolio = {}
total_value = 0

print(Fore.CYAN + "----- Welcome to Stock Portfolio Tracker -----")

while True:
    stock = input(Fore.YELLOW + "Enter stock symbol (AAPL/TSLA/GOOG/MSFT) or 'done' to finish: ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print(Fore.RED + "❌ Stock not found! Try again.")
        continue
    
    qty = int(input(Fore.GREEN + f"Enter quantity of {stock}: "))
    portfolio[stock] = portfolio.get(stock, 0) + qty

# Calculate total investment
for stock, qty in portfolio.items():
    total_value += stock_prices[stock] * qty

print(Fore.CYAN + "\n----- Portfolio Summary -----")
print(Fore.MAGENTA + "Your Stocks:", portfolio)
print(Fore.GREEN + "Total Investment Value:", total_value)

# Ask to save
save = input(Fore.YELLOW + "Save result to CSV file (yes/no)? ").lower()
if save == "yes":
    with open("portfolio_result.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Stock", "Quantity", "Price", "Total Value"])

        for stock, qty in portfolio.items():
            writer.writerow([stock, qty, stock_prices[stock], stock_prices[stock] * qty])

        writer.writerow([])
        writer.writerow(["Overall Total", "", "", total_value])
    
    print(Fore.GREEN + "✔ Saved as 'portfolio_result.csv'")