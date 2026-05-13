import numpy as np
import pandas as pd

# Set seed for reproducibility (Seed 0 ensures some trades occur in 60 days)
np.random.seed(0)

def simulate_bitcoin_prices(days, start_price=50000, volatility=0.04, drift=0.001):
    """
    Simulates Bitcoin price data using Geometric Brownian Motion.
    """
    returns = np.random.normal(drift, volatility, days)
    price_path = start_price * np.exp(np.cumsum(returns))
    return price_path

def main():
    # 1. Simulate 60 days of Bitcoin price data
    days = 60
    prices = simulate_bitcoin_prices(days)
    dates = pd.date_range(start="2023-01-01", periods=days)
    df = pd.DataFrame({'Price': prices}, index=dates)

    # 2. Calculate 7-day and 30-day Moving Averages
    df['7MA'] = df['Price'].rolling(window=7).mean()
    df['30MA'] = df['Price'].rolling(window=30).mean()

    # 3. Implement 'Golden Cross' trading algorithm
    # Initial portfolio setup
    cash = 10000.0
    btc_holdings = 0.0
    position = False  # False = Cash, True = BTC

    print(f"{'Date':<12} | {'Price':<10} | {'7MA':<10} | {'30MA':<10} | {'Action':<10} | {'Cash':<10} | {'BTC':<10} | {'Total Value':<10}")
    print("-" * 95)

    ledger = []

    for i in range(len(df)):
        date = df.index[i].date()
        price = df['Price'].iloc[i]
        ma7 = df['7MA'].iloc[i]
        ma30 = df['30MA'].iloc[i]

        action = "WAIT"

        # Golden Cross logic:
        # Buy when 7MA crosses above 30MA
        # Sell when 7MA crosses below 30MA
        # We need both MAs to be valid (not NaN)
        if not np.isnan(ma7) and not np.isnan(ma30):
            if ma7 > ma30 and not position:
                # Buy
                btc_holdings = cash / price
                cash = 0.0
                position = True
                action = "BUY"
            elif ma7 < ma30 and position:
                # Sell
                cash = btc_holdings * price
                btc_holdings = 0.0
                position = False
                action = "SELL"

        total_value = cash + (btc_holdings * price)

        print(f"{str(date):<12} | {price:10.2f} | {ma7:10.2f} | {ma30:10.2f} | {action:<10} | {cash:10.2f} | {btc_holdings:10.4f} | {total_value:10.2f}")

        if action != "WAIT":
            ledger.append({
                'Date': date,
                'Action': action,
                'Price': price,
                'Cash': cash,
                'BTC': btc_holdings,
                'TotalValue': total_value
            })

    # Final performance
    final_price = df['Price'].iloc[-1]
    final_value = cash + (btc_holdings * final_price)
    profit = final_value - 10000.0
    roi = (profit / 10000.0) * 100

    print("-" * 95)
    print(f"Final Portfolio Performance:")
    print(f"Starting Capital: $10,000.00")
    print(f"Ending Value:     ${final_value:,.2f}")
    print(f"Total Profit:     ${profit:,.2f}")
    print(f"ROI:              {roi:.2f}%")

if __name__ == "__main__":
    main()
