
import pandas as pd
import numpy as np


def calculate_realized_volatility():

    # Load daily returns
    returns = pd.read_csv(
        "data/processed/spy_returns.csv",
        index_col=0,
        parse_dates=True
    )

    # Calculate annualized rolling volatility
    volatility_5d = (
        returns["daily_return"]
        .rolling(window=5)
        .std()
        * np.sqrt(252)
    )

    volatility_20d = (
        returns["daily_return"]
        .rolling(window=20)
        .std()
        * np.sqrt(252)
    )

    # Combine both volatility measures
    volatility = pd.DataFrame({
        "volatility_5d": volatility_5d,
        "volatility_20d": volatility_20d
    })

    # Remove rows without enough historical observations
    volatility = volatility.dropna()

    # Save the results
    volatility.to_csv(
        "data/processed/spy_volatility.csv"
    )

    print(f"Calculated volatility for {len(volatility)} observations.")
    print(volatility.head())


if __name__ == "__main__":
    calculate_realized_volatility()
