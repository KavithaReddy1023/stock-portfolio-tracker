# Step 1: Define stock prices using a dictionary

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 400,
    "AMZN": 170,
    "NVDA": 500
}

# Step 2: Create an empty list to store stock details

portfolio = []

# Step 3: Display the welcome message

print("=" * 45)
print("       WELCOME TO STOCK PORTFOLIO TRACKER")
print("=" * 45)

# Step 4: Display available stocks and their prices

print("\nAvailable Stocks and Prices:")

for stock, price in stock_prices.items():
    print(f"{stock} : ${price}")

# Step 5: Ask the user to enter stock details

while True:

    stock_name = input(
        "\nEnter stock name (or type DONE to finish): "
    ).upper().strip()

    # Check whether the user wants to finish

    if stock_name == "DONE":
        break

    # Step 6: Check whether the stock is available

    if stock_name not in stock_prices:
        print("Sorry! Stock not available. Please try again.")
        continue

    # Step 7: Get the stock quantity

    try:
        quantity = int(input("Enter number of shares: "))

        if quantity <= 0:
            print("Please enter a quantity greater than zero.")
            continue

    except ValueError:
        print("Invalid input! Please enter a whole number.")
        continue

    # Step 8: Calculate the investment value

    price = stock_prices[stock_name]
    investment = price * quantity

    # Step 9: Store the details in the portfolio

    portfolio.append({
        "stock": stock_name,
        "price": price,
        "quantity": quantity,
        "investment": investment
    })

    print(f"Stock Name: {stock_name}")
    print(f"Stock Price: ${price}")
    print(f"Quantity: {quantity}")
    print(f"Investment Value: ${investment}")

# Step 10: Calculate total investment

total_investment = sum(
    item["investment"] for item in portfolio
)

# Step 11: Display the final portfolio summary

print("\n" + "=" * 45)
print("          STOCK PORTFOLIO SUMMARY")
print("=" * 45)

if portfolio:

    for item in portfolio:
        print(
            f"{item['stock']} | "
            f"Price: ${item['price']} | "
            f"Quantity: {item['quantity']} | "
            f"Total: ${item['investment']}"
        )

    print("-" * 45)
    print(f"TOTAL INVESTMENT VALUE: ${total_investment}")

else:
    print("No stocks were added to your portfolio.")

print("=" * 45)
print("       THANK YOU FOR USING OUR TRACKER!")
print("=" * 45)

# Step 12: Save the portfolio summary in a text file

with open("portfolio_summary.txt", "w") as file:

    file.write("STOCK PORTFOLIO SUMMARY\n")
    file.write("=" * 30 + "\n")

    for item in portfolio:
        file.write(
            f"{item['stock']} - "
            f"Price: ${item['price']}, "
            f"Quantity: {item['quantity']}, "
            f"Investment: ${item['investment']}\n"
        )

    file.write(f"\nTotal Investment: ${total_investment}\n")

print("\nPortfolio summary saved successfully!")