
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, mean_absolute_error
import numpy as np


def create_train_test_split(regime_percentile=0.75):
    # Load our completed analysis dataset
    data = pd.read_csv(
        "data/processed/volatility_analysis.csv",
        index_col=0,
        parse_dates=True
    )

    # Sort observations chronologically
    data = data.sort_index()

    # Find the date corresponding to 70% of our observations
    split_index = int(len(data) * 0.70)
    split_date = data.index[split_index]

    # Separate training and testing observations
    train = data.iloc[:split_index]
    test = data.iloc[split_index:]

    # Remove the final 60 training observations
    # to prevent overlapping future-volatility windows
    train = train.iloc[:-60]


    # Calculate the regime threshold using training data only
    regime_threshold = train["volatility_20d"].quantile(regime_percentile)

    # Classify training observations
    train = train.copy()
    train["regime"] = "calm"
    train.loc[
        train["volatility_20d"] >= regime_threshold,
        "regime"
    ] = "turbulent"

    # Apply the same threshold to testing observations
    test = test.copy()
    test["regime"] = "calm"
    test.loc[
        test["volatility_20d"] >= regime_threshold,
        "regime"
    ] = "turbulent"

    print(f"\nTraining regime threshold: {regime_threshold:.4f}")
    print(f"Training threshold (%): {regime_threshold * 100:.2f}%")

    print("\nTRAINING REGIME COUNTS")
    print(train["regime"].value_counts())

    print("\nTESTING REGIME COUNTS")
    print(test["regime"].value_counts())


    print("TRAINING DATA")
    print(f"Observations: {len(train)}")
    print(f"Date range: {train.index.min().date()} to {train.index.max().date()}")

    print("\nTESTING DATA")
    print(f"Observations: {len(test)}")
    print(f"Date range: {test.index.min().date()} to {test.index.max().date()}")

    print(f"\nOriginal split date: {split_date.date()}")
    return train, test




def run_forecast(train, test, predictor, target):
    X_train = train[[predictor]]
    y_train = train[target]

    X_test = test[[predictor]]
    y_test = test[target]

    model = LinearRegression()
    model.fit(X_train, y_train)

    predictions = model.predict(X_test)

    results = test[["regime", target]].copy()
    results["prediction"] = predictions

    metrics = []

    for regime in ["calm", "turbulent"]:
        subset = results[results["regime"] == regime]

        rmse = np.sqrt(
            mean_squared_error(subset[target], subset["prediction"])
        )
        mae = mean_absolute_error(
            subset[target], subset["prediction"]
        )

        metrics.append({
            "model": "Regression",
            "predictor": predictor,
            "target": target,
            "regime": regime,
            "observations": len(subset),
            "RMSE": rmse,
            "MAE": mae
        })

    return metrics



def run_baseline(train, test, target):
    results = test[["regime", target]].copy()

    # Predict the overall average from the training data
    results["prediction"] = train[target].mean()

    metrics = []

    for regime in ["calm", "turbulent"]:
        subset = results[results["regime"] == regime]

        rmse = np.sqrt(
            mean_squared_error(subset[target], subset["prediction"])
        )
        mae = mean_absolute_error(
            subset[target], subset["prediction"]
        )

        metrics.append({
            "model": "Unconditional baseline",
            "predictor": None,
            "target": target,
            "regime": regime,
            "observations": len(subset),
            "RMSE": rmse,
            "MAE": mae
        })

    return metrics


def run_regime_baseline(train, test, target):
    results = test[["regime", target]].copy()

    # Calculate average future volatility separately for each training regime
    regime_means = train.groupby("regime")[target].mean()

    # Predict using the corresponding regime's training average
    results["prediction"] = results["regime"].map(regime_means)

    metrics = []

    for regime in ["calm", "turbulent"]:
        subset = results[results["regime"] == regime]

        rmse = np.sqrt(
            mean_squared_error(subset[target], subset["prediction"])
        )
        mae = mean_absolute_error(
            subset[target], subset["prediction"]
        )

        metrics.append({
            "model": "Regime-specific baseline",
            "predictor": None,
            "target": target,
            "regime": regime,
            "observations": len(subset),
            "RMSE": rmse,
            "MAE": mae
        })

    return metrics


if __name__ == "__main__":

    all_results = []

    # Test three different regime thresholds
    percentiles = [0.70, 0.75, 0.80]

    historical_columns = [
        "volatility_5d",
        "volatility_20d"
    ]

    future_columns = [
        "future_vol_5d",
        "future_vol_20d",
        "future_vol_60d"
    ]

    for percentile in percentiles:

        print("\n" + "=" * 60)
        print(f"TESTING {int(percentile * 100)}TH PERCENTILE THRESHOLD")
        print("=" * 60)

        train, test = create_train_test_split(
            regime_percentile=percentile
        )

        current_results = []

        for target in future_columns:

            # Unconditional baseline
            current_results.extend(
                run_baseline(train, test, target)
            )

            # Regime-specific baseline
            current_results.extend(
                run_regime_baseline(train, test, target)
            )

            # Regression models
            for predictor in historical_columns:
                current_results.extend(
                    run_forecast(train, test, predictor, target)
                )

        # Label each result with its threshold
        for result in current_results:
            result["threshold_percentile"] = percentile

        # Add this threshold's results to the complete collection
        all_results.extend(current_results)

    # Combine all results into one DataFrame
    results_df = pd.DataFrame(all_results)

    # Save robustness results separately
    results_df.to_csv(
        "reports/threshold_robustness_results.csv",
        index=False
    )

    print("\nROBUSTNESS CHECK RESULTS")
    print(results_df.to_string(index=False))

    print("\nResults saved to reports/threshold_robustness_results.csv")
