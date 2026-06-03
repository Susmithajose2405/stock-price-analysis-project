import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("stock_data.csv")

print(df.head())

# Convert date column
df['Date'] = pd.to_datetime(df['Date'])

# Plot stock price
plt.figure(figsize=(10,5))
plt.plot(df['Date'], df['SP500'])

plt.title("S&P 500 Stock Trend")
plt.xlabel("Date")
plt.ylabel("Price")

plt.show()