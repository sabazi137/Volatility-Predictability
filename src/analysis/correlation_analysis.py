
import pandas as pd


def analyze_correlations():

    # Load our research dataset
    data = pd.read_csv(
        "data/processed/volatility_analysis.csv",
        index_col=0,
        parse_dates=True
    )

    historical_columns = [
        "volatility_5d",
        "volatility_20d"
    ]

    future_columns = [
        "future_vol_5d",
        "future_vol_20d",
        "future_vol_60d"
    ]

    # Analyze each market regime separately
    for regime in ["calm", "turbulent"]:

        subset = data[data["regime"] == regime]

        correlations = subset[
            historical_columns + future_columns
        ].corr()

        # Extract only historical-to-future correlations
        results = correlations.loc[
            historical_columns,
            future_columns
        ]

        print(f"\n{regime.upper()} MARKET CORRELATIONS")
        print(results.round(3))


if __name__ == "__main__":
    analyze_correlations()
