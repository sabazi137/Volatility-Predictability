import yfinance as yf
from pathlib import Path


def fetch_spy_data(start="2015-01-01"):
    """
    Download historical SPY price data from Yahoo Finance
    and save it to data/raw/.
    """

    data = yf.download(
        "SPY",
        start=start,
        auto_adjust=True,
        progress=False
    )

    if data.empty:
        raise ValueError("No data was downloaded.")

    # Keep only the closing price
    prices = data[["Close"]].copy()
    prices.columns = ["close"]

    # Save the data
    output_path = Path("data/raw/spy_prices.csv")
    prices.to_csv(output_path)

    print(f"Downloaded {len(prices)} observations.")
    print(f"Date range: {prices.index.min()} to {prices.index.max()}")
    print(f"Saved to {output_path}")


if __name__ == "__main__":
    fetch_spy_data()