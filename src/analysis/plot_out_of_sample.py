
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np



def plot_rmse_results():
    results = pd.read_csv("reports/out_of_sample_results.csv")

    targets = [
        "future_vol_5d",
        "future_vol_20d",
        "future_vol_60d"
    ]

    target_labels = ["5-Day Forecast", "20-Day Forecast", "60-Day Forecast"]

    models = [
        "Unconditional baseline",
        "Regime-specific baseline",
        "Regression (5-day volatility)",
        "Regression (20-day volatility)"
    ]

    for target, label in zip(targets, target_labels):

        subset = results[results["target"] == target]

        # Create separate panels for calm and turbulent regimes
        fig, axes = plt.subplots(1, 2, figsize=(15, 6))

        for ax, regime in zip(axes, ["calm", "turbulent"]):

            regime_data = subset[subset["regime"] == regime]
            values = []

            for model in models:

                if model == "Regression (5-day volatility)":
                    model_data = regime_data[
                        (regime_data["model"] == "Regression") &
                        (regime_data["predictor"] == "volatility_5d")
                    ]

                elif model == "Regression (20-day volatility)":
                    model_data = regime_data[
                        (regime_data["model"] == "Regression") &
                        (regime_data["predictor"] == "volatility_20d")
                    ]

                else:
                    model_data = regime_data[
                        regime_data["model"] == model
                    ]

                values.append(model_data["RMSE"].iloc[0])

            ax.bar(models, values)

            ax.set_title(regime.capitalize() + " Regime")
            ax.set_ylabel("Root Mean Squared Error")
            ax.tick_params(axis="x", rotation=25)
            ax.grid(axis="y", alpha=0.3)

        fig.suptitle(f"Out-of-Sample RMSE: {label}")
        plt.tight_layout()

        filename = f"figures/rmse_{target}.png"
        plt.savefig(filename, dpi=300, bbox_inches="tight")
        plt.close()

        print(f"Saved {filename}")


if __name__ == "__main__":
    plot_rmse_results()