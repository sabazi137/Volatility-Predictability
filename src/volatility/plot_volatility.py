
import pandas as pd
import matplotlib.pyplot as plt


def plot_volatility():

    # Load calculated volatility
    volatility = pd.read_csv(
        "data/processed/spy_volatility.csv",
        index_col=0,
        parse_dates=True
    )

    # Create the figure
    plt.figure(figsize=(14, 6))

    # Plot both volatility measures
    plt.plot(
        volatility.index,
        volatility["volatility_5d"],
        label="5-day volatility",
        alpha=0.7
    )

    plt.plot(
        volatility.index,
        volatility["volatility_20d"],
        label="20-day volatility",
        alpha=0.8
    )

    # Add labels and title
    plt.title("Historical Realized Volatility of SPY")
    plt.xlabel("Date")
    plt.ylabel("Annualized Volatility")
    plt.legend()
    plt.grid(alpha=0.3)

    # Adjust layout
    plt.tight_layout()

    # Save the figure
    plt.savefig("figures/realized_volatility.png", dpi=300)

    print("Graph saved to figures/realized_volatility.png")


if __name__ == "__main__":
    plot_volatility()
