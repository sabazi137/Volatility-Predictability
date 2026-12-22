
import pandas as pd


def classify_regimes():

    # Load historical volatility
    volatility = pd.read_csv(
        "data/processed/spy_volatility.csv",
        index_col=0,
        parse_dates=True
    )

    # Calculate the 75th percentile of 20-day volatility
    threshold = volatility["volatility_20d"].quantile(0.75)

    # Classify each observation
    volatility["regime"] = "calm"

    volatility.loc[
        volatility["volatility_20d"] >= threshold,
        "regime"
    ] = "turbulent"

    # Save the classified data
    volatility.to_csv(
        "data/processed/spy_regimes.csv"
    )

    # Display summary statistics
    print(f"Turbulence threshold: {threshold:.2%}")

    print("\nRegime counts:")
    print(volatility["regime"].value_counts())

    print("\nSample observations:")
    print(volatility.head())


if __name__ == "__main__":
    classify_regimes()
