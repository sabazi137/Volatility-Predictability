
import pandas as pd


def prepare_dataset():

    # Load historical volatility
    historical = pd.read_csv(
        "data/processed/spy_volatility.csv",
        index_col=0,
        parse_dates=True
    )

    # Load regime classifications
    regimes = pd.read_csv(
        "data/processed/spy_regimes.csv",
        index_col=0,
        parse_dates=True
    )

    # Load future volatility
    future = pd.read_csv(
        "data/processed/spy_future_volatility.csv",
        index_col=0,
        parse_dates=True
    )

    # Combine all datasets using their dates
    dataset = historical.join(
        regimes[["regime"]]
    ).join(future)

    # Remove observations missing any required variable
    dataset = dataset.dropna()

    # Save the combined dataset
    dataset.to_csv(
        "data/processed/volatility_analysis.csv"
    )

    print(f"Final dataset: {len(dataset)} observations.")
    print("\nColumns:")
    print(dataset.columns.tolist())

    print("\nFirst observations:")
    print(dataset.head())

    print("\nRegime distribution:")
    print(dataset["regime"].value_counts())


if __name__ == "__main__":
    prepare_dataset()
