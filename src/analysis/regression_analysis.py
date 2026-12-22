
import pandas as pd
from scipy.stats import linregress


def analyze_regressions():

    # Load research dataset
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

    for regime in ["calm", "turbulent"]:

        subset = data[data["regime"] == regime]

        print(f"\n{'=' * 50}")
        print(f"{regime.upper()} MARKET REGRESSIONS")
        print(f"{'=' * 50}")

        for historical in historical_columns:

            for future in future_columns:

                result = linregress(
                    subset[historical],
                    subset[future]
                )

                print(f"\n{historical} -> {future}")
                print(f"Slope: {result.slope:.4f}")
                print(f"R-squared: {result.rvalue ** 2:.4f}")


if __name__ == "__main__":
    analyze_regressions()
