
import pandas as pd
import matplotlib.pyplot as plt


def plot_threshold_robustness():

    results = pd.read_csv(
        "reports/threshold_robustness_results.csv"
    )

    # Focus on turbulent-regime observations
    results = results[results["regime"] == "turbulent"]

    # Keep the two baselines and both regression specifications separate
    results["model_label"] = results["model"]

    results.loc[
        (results["model"] == "Regression") &
        (results["predictor"] == "volatility_5d"),
        "model_label"
    ] = "Regression (5-day)"

    results.loc[
        (results["model"] == "Regression") &
        (results["predictor"] == "volatility_20d"),
        "model_label"
    ] = "Regression (20-day)"

    targets = [
        ("future_vol_5d", "5-Day Forecast"),
        ("future_vol_20d", "20-Day Forecast"),
        ("future_vol_60d", "60-Day Forecast")
    ]

    models = [
        "Unconditional baseline",
        "Regime-specific baseline",
        "Regression (5-day)",
        "Regression (20-day)"
    ]

    for target, title in targets:

        subset = results[results["target"] == target]

        fig, ax = plt.subplots(figsize=(10, 6))

        for model in models:

            model_data = subset[
                subset["model_label"] == model
            ].sort_values("threshold_percentile")

            ax.plot(
                model_data["threshold_percentile"] * 100,
                model_data["RMSE"],
                marker="o",
                linewidth=2,
                label=model
            )

        ax.set_title(
            f"Turbulent-Regime Forecasting Error: {title}"
        )

        ax.set_xlabel("Turbulent-Regime Threshold (Percentile)")
        ax.set_ylabel("Root Mean Squared Error")

        ax.set_xticks([70, 75, 80])
        ax.legend()
        ax.grid(alpha=0.3)

        plt.tight_layout()

        filename = f"figures/threshold_robustness_{target}.png"

        plt.savefig(filename, dpi=300, bbox_inches="tight")
        plt.close()

        print(f"Saved {filename}")


if __name__ == "__main__":
    plot_threshold_robustness()
