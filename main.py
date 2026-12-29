
# Import required libraries
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

print("FinanceForecaster - Stock Data Analysis")

# Step 1: Download stock data
tickers = ["AAPL", "MSFT", "TSLA"]

stock_data = yf.download(
    tickers,
    period="2y",
    interval="1d",
    auto_adjust=True
)

# Step 2: Display first 5 rows
print("\nFirst 5 Rows:")
print(stock_data.head())

# Step 3: Display DataFrame information
print("\nDataFrame Information:")
stock_data.info()

# Step 4: Check index type
print("\nIndex Type:")
print(type(stock_data.index))

# Step 5: Extract closing prices
close_prices = stock_data["Close"]

print("\nClosing Prices:")
print(close_prices.head())

# Step 6: Create stock price graph
plt.figure(figsize=(12, 6))

plt.plot(close_prices["AAPL"], label="Apple")
plt.plot(close_prices["MSFT"], label="Microsoft")
plt.plot(close_prices["TSLA"], label="Tesla")

plt.title("Stock Closing Prices - Last 2 Years")
plt.xlabel("Date")
plt.ylabel("Closing Price (USD)")

plt.legend()
plt.grid(True)
plt.tight_layout()

# Step 7: Save graph
plt.savefig("stock_prices.png")

print("\nGraph saved successfully as stock_prices.png")

# Step 8: Display graph
plt.show()
# Step 9: Calculate Daily Returns

daily_returns = close_prices.pct_change()

print("\nDaily Returns:")
print(daily_returns.head())

# Step 10: Calculate Returns for Apple

apple_returns = daily_returns["AAPL"].dropna()

print("\nApple Daily Returns:")
print(apple_returns.head())
# Step 9: Calculate Daily Returns

daily_returns = close_prices.pct_change()

print("\nDaily Returns:")
print(daily_returns.head())

# Step 10: Apple Daily Returns

apple_returns = daily_returns["AAPL"].dropna()

print("\nApple Daily Returns:")
print(apple_returns.head())
# Step 11: Plot Daily Returns Histogram

plt.figure(figsize=(10, 6))

plt.hist(apple_returns, bins=50, edgecolor="black")

plt.title("Apple Daily Returns Distribution")
plt.xlabel("Daily Returns")
plt.ylabel("Frequency")

plt.grid(True)
plt.tight_layout()

plt.savefig("apple_returns_histogram.png")

print("Histogram saved successfully!")

plt.show()

# Step 12: Calculate Moving Averages

apple_prices = close_prices["AAPL"]

ma_20 = apple_prices.rolling(window=20).mean()
ma_50 = apple_prices.rolling(window=50).mean()

print("\n20-Day Moving Average:")
print(ma_20.tail())

print("\n50-Day Moving Average:")
print(ma_50.tail())

# Step 13: Plot Moving Averages

plt.figure(figsize=(12, 6))

plt.plot(apple_prices, label="Apple Closing Price")
plt.plot(ma_20, label="20-Day Moving Average")
plt.plot(ma_50, label="50-Day Moving Average")

plt.title("Apple Stock Price with Moving Averages")
plt.xlabel("Date")
plt.ylabel("Price (USD)")

plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig("apple_moving_averages.png")

print("Moving Average graph saved successfully!")

plt.show()

# Step 14: Calculate Stock Volatility

volatility = daily_returns.std()

print("\nStock Volatility Comparison:")
print(volatility)

# Step 15: Create Volatility Table

volatility_table = pd.DataFrame({
    "Stock": volatility.index,
    "Volatility": volatility.values
})

print("\nVolatility Comparison Table:")
print(volatility_table)
print("\nStock Market Analysis:")

print("1. AAPL has the lowest daily volatility at 1.84%.")

print("2. MSFT has slightly higher daily volatility at 1.91%.")

print("3. TSLA has the highest daily volatility at 3.56%.")

print("4. TSLA showed more variation in daily returns than AAPL and MSFT.")

