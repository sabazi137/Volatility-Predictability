
import pandas as pd
import numpy as np


def calculate_future_volatility():

    # Load daily returns
    returns = pd.read_csv(
        "data/processed/spy_returns.csv",
        index_col=0,
        parse_dates=True
    )["daily_return"]

    # Define forecasting horizons
    horizons = [5, 20, 60]

    # Create a DataFrame to store future volatility
    future_volatility = pd.DataFrame(index=returns.index)

    # Calculate future realized volatility for each horizon
    for horizon in horizons:

        future_volatility[f"future_vol_{horizon}d"] = (
            returns.shift(-1)
            .rolling(window=horizon)
            .std()
            .shift(-(horizon - 1))
            * np.sqrt(252)
        )

    # Remove observations without complete future windows
    future_volatility = future_volatility.dropna()

    # Save results
    future_volatility.to_csv(
        "data/processed/spy_future_volatility.csv"
    )

    print(f"Calculated future volatility for {len(future_volatility)} observations.")
    print("\nFirst observations:")
    print(future_volatility.head())


if __name__ == "__main__":
    calculate_future_volatility()
