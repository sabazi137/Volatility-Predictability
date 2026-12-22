
import pandas as pd


def compare_regimes():

    # Load our combined dataset
    data = pd.read_csv(
        "data/processed/volatility_analysis.csv",
        index_col=0,
        parse_dates=True
    )

    # Variables we want to compare
    future_columns = [
        "future_vol_5d",
        "future_vol_20d",
        "future_vol_60d"
    ]

    # Calculate average future volatility by regime
    averages = data.groupby("regime")[future_columns].mean()

    # Calculate median future volatility by regime
    medians = data.groupby("regime")[future_columns].median()

    print("AVERAGE FUTURE VOLATILITY")
    print(averages)

    print("\nMEDIAN FUTURE VOLATILITY")
    print(medians)

    # Calculate the difference between regimes
    difference = averages.loc["turbulent"] - averages.loc["calm"]

    print("\nTURBULENT MINUS CALM")
    print(difference)


if __name__ == "__main__":
    compare_regimes()
