
import pandas as pd


def calculate_returns():

    # Load historical SPY prices
    prices = pd.read_csv(
        "data/raw/spy_prices.csv",
        index_col=0,
        parse_dates=True
    )

    # Calculate daily percentage returns
    returns = prices.pct_change()

    # Remove the first row, which has no previous price
    returns = returns.dropna()

    # Rename the column
    returns.columns = ["daily_return"]

    # Save the returns
    returns.to_csv("data/processed/spy_returns.csv")

    print(f"Calculated {len(returns)} daily returns.")
    print(f"Saved to data/processed/spy_returns.csv")


if __name__ == "__main__":
    calculate_returns()
