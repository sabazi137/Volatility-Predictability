# The Regime Dependence of Volatility Predictability

## Abstract

This project investigates whether historical market volatility provides different levels of predictive information across calm and turbulent market regimes. Using daily SPY price data from 2015 through 2026, the analysis examines the relationship between trailing realized volatility and future realized volatility over 5-, 20-, and 60-trading-day horizons.

The project combines exploratory statistical analysis with out-of-sample forecasting experiments to evaluate whether volatility predictability varies across market conditions. It also examines the sensitivity of the results to alternative definitions of turbulent market regimes. The findings suggest that historical volatility is generally more strongly associated with future volatility during turbulent periods, although this relationship does not consistently translate into superior out-of-sample forecasting performance.

## Research Question

**How does the predictive power of historical market volatility vary across calm and turbulent market regimes, and how does this relationship change across forecasting horizons?**

## Motivation

Volatility clustering is a well-documented characteristic of financial markets: periods of unusually large price movements tend to be followed by further periods of elevated volatility. This suggests that historical volatility may contain useful information about future market conditions.

However, the predictive relationship may not be constant across market environments. Historical volatility could be more informative during turbulent periods, when elevated volatility tends to persist, than during relatively calm markets. Additionally, the usefulness of recent volatility may diminish as the forecasting horizon increases.

This project investigates these relationships using historical S&P 500 ETF data, comparing volatility predictability across market regimes and forecasting horizons. Rather than attempting to predict market direction or develop a profitable trading strategy, the objective is to evaluate the accuracy of different volatility forecasting approaches.

---

## Data

The analysis uses daily price data for the **SPDR S&P 500 ETF Trust (SPY)** as a proxy for the broader U.S. equity market.

- **Source:** Yahoo Finance, accessed through `yfinance`
- **Sample period:** January 2, 2015 – December 7, 2026
- **Price observations:** 3,000
- **Daily return observations:** 2,999

Adjusted closing prices are used to calculate daily percentage returns:

$$
r_t = \frac{P_t-P_{t-1}}{P_{t-1}}
$$

where $P_t$ represents the adjusted closing price on trading day $t$.

## Methodology

### 1. Measuring Historical Volatility

Historical volatility is calculated using rolling standard deviations of daily returns over two lookback windows:

- **5-day historical volatility**
- **20-day historical volatility**

Both measures are annualized using:

$$
\sigma_{t,h} = SD(r_{t-h+1},\ldots,r_t)\sqrt{252}
$$

where $h$ represents the lookback window and 252 approximates the number of trading days in a year.

### 2. Defining Market Regimes

Market observations are classified into two regimes based on trailing 20-day realized volatility:

- **Calm:** Volatility below the selected threshold.
- **Turbulent:** Volatility at or above the selected threshold.

The primary exploratory analysis uses the 75th percentile of full-sample 20-day volatility as the threshold. This produces an initial threshold of approximately 18.01%.

For out-of-sample forecasting, the threshold is recalculated using training data only and then applied unchanged to the testing data. This prevents future observations from influencing the regime classification threshold.

To examine sensitivity to the regime definition, three alternative thresholds are evaluated:

- 70th percentile
- 75th percentile
- 80th percentile

## 3. Project Purpose

This project was developed as part of the University of Michigan's **Michigan Finance and Mathematics Society (MFAMS)**. Its purpose is to explore a quantitative finance research question using real-world financial market data, statistical analysis, and empirical forecasting methods.

Beyond investigating the relationship between historical and future market volatility, the project provided an opportunity to develop practical skills in data collection, Python programming, statistical modeling, and quantitative research. The broader goal was to approach a financial question through mathematical reasoning, experimentation, and critical evaluation of empirical results.

### 4. Measuring Future Volatility

Future realized volatility is calculated over three forecasting horizons:

- **5 trading days**
- **20 trading days**
- **60 trading days**

For each observation at time $t$, future volatility is the annualized standard deviation of returns occurring over the subsequent $h$ trading days.

This produces three outcome variables:

- `future_vol_5d`
- `future_vol_20d`
- `future_vol_60d`

### 5. Exploratory Analysis

Before evaluating out-of-sample forecasts, the project examines the relationship between historical and future volatility through:

- Mean and median future volatility comparisons across regimes.
- Pearson correlations between historical and future volatility.
- Simple linear regressions relating historical volatility to future volatility.

These analyses provide an initial understanding of how volatility persistence differs across market conditions and forecasting horizons.

### 6. Out-of-Sample Forecasting

The dataset is divided chronologically into training and testing samples, with approximately 70% allocated to training and 30% to testing.

A 60-observation gap is introduced between the two samples to prevent training observations' future-volatility targets from extending into the testing period.

| Sample | Start | End |
|---|---|---|
| Training | Feb. 2, 2015 | Dec. 14, 2022 |
| Testing | Mar. 15, 2023 | Sept. 11, 2026 |

Three forecasting approaches are compared:

**Unconditional Baseline**

Predicts future volatility using the overall average future volatility observed in the training sample.

**Regime-Specific Baseline**

Predicts future volatility using the training-sample average corresponding to the observation's current market regime.

**Linear Regression**

Estimates a linear relationship between historical and future volatility. Separate models are estimated using either 5-day or 20-day historical volatility as the predictor.

Each model is evaluated separately on calm and turbulent testing observations.

Forecasting performance is measured using:

$$
RMSE = \sqrt{\frac{1}{n}\sum_{i=1}^{n}(y_i-\hat{y}_i)^2}
$$

$$
MAE = \frac{1}{n}\sum_{i=1}^{n}|y_i-\hat{y}_i|
$$

Lower RMSE and MAE indicate better forecasting accuracy.

---

## Exploratory Findings

### Volatility Over Time

The historical volatility series exhibits periods of substantial variation and clustering. The 5-day measure is considerably more responsive to short-term market movements, while the 20-day measure is smoother and captures more persistent changes in market conditions.

![Historical Realized Volatility](figures/realized_volatility.png)

### Differences Across Market Regimes

The initial exploratory analysis finds substantially higher future volatility during turbulent market conditions across all three forecasting horizons.

| Forecast Horizon | Calm Mean | Turbulent Mean |
|---|---:|---:|
| 5 days | 10.93% | 22.68% |
| 20 days | 12.32% | 22.15% |
| 60 days | 14.08% | 19.60% |

The difference between turbulent and calm market conditions becomes smaller as the forecasting horizon increases.

### Historical Volatility and Future Volatility

Historical volatility is positively correlated with future volatility in both regimes. However, the correlations are consistently stronger in turbulent markets.

For example, the correlation between 5-day historical volatility and 5-day future volatility is:

- **Calm markets:** 0.313
- **Turbulent markets:** 0.588

Correlations also generally decline as the forecasting horizon increases, suggesting that recent volatility becomes less informative over longer horizons.

These findings are descriptive and do not, by themselves, establish out-of-sample forecasting performance.

---

## Out-of-Sample Findings

The out-of-sample analysis provides a more demanding test of whether historical volatility improves forecasts beyond simple baseline approaches.

### Primary Findings

Using the 75th-percentile regime threshold:

- The regime-specific baseline generally produces the lowest RMSE across the tested forecasting horizons.
- Neither regression model consistently improves on the regime-specific baseline.
- At the 60-day horizon, the unconditional baseline performs slightly better than the regime-specific baseline in turbulent markets.
- The 5-day historical-volatility regression provides some improvements under MAE, but these improvements are not consistent across forecasting horizons and regimes.

These results suggest that identifying the current market regime may be more useful than relying on a simple linear relationship between historical and future volatility.

### Threshold Robustness

The analysis is repeated using the 70th, 75th, and 80th percentile thresholds.

The turbulent-regime results reveal several patterns:

- **5-day forecasts:** The best-performing model changes with the threshold. Regression performs slightly better at the 70th percentile, while the regime-specific baseline performs best at the 75th percentile.
- **20-day forecasts:** The regime-specific baseline consistently achieves the lowest RMSE across all three thresholds.
- **60-day forecasts:** The unconditional baseline consistently achieves the lowest RMSE across all three thresholds.

The findings therefore suggest that the predictive usefulness of historical volatility depends on both the forecasting horizon and the definition of a turbulent regime.

#### Threshold Sensitivity: 5-Day Forecast

![5-Day Threshold Robustness](figures/threshold_robustness_future_vol_5d.png)

#### Threshold Sensitivity: 20-Day Forecast

![20-Day Threshold Robustness](figures/threshold_robustness_future_vol_20d.png)

#### Threshold Sensitivity: 60-Day Forecast

![60-Day Threshold Robustness](figures/threshold_robustness_future_vol_60d.png)

---

## Discussion

The results provide evidence that the relationship between historical and future volatility varies across market regimes and forecasting horizons.

During turbulent periods, historical volatility exhibits stronger correlations with future volatility. Nevertheless, stronger correlations do not necessarily translate into better out-of-sample forecasts.

In particular, the regression models generally fail to outperform the simpler regime-specific baseline. This suggests that recognizing elevated market volatility may provide useful forecasting information without requiring a more complicated linear model.

The differences across forecasting horizons are also notable. At shorter horizons, recent volatility can provide useful information about future conditions. At intermediate horizons, conditioning forecasts on the current regime appears particularly useful. At longer horizons, the advantage of conditioning forecasts on the current regime becomes less apparent.

Overall, the results suggest that volatility predictability is not uniform across market conditions or forecasting horizons.

## Limitations

Several limitations should be considered when interpreting the findings:

1. **Single market proxy:** The analysis uses SPY as a proxy for the broader U.S. equity market. Results may differ for individual stocks, other asset classes, or international markets.

2. **Regime definition:** Calm and turbulent conditions are defined using percentile-based thresholds. Although alternative thresholds are tested, the conclusions remain dependent on this classification approach.

3. **Small turbulent testing samples:** The testing sample contains relatively few turbulent observations, particularly under the 80th-percentile threshold. This makes performance estimates more sensitive to individual observations.

4. **Overlapping forecast windows:** Future volatility is calculated over overlapping windows. Consequently, adjacent forecasting targets are not independent, which limits the interpretation of conventional statistical significance and uncertainty estimates.

5. **Simple forecasting models:** The regression models capture only linear relationships and may not capture more complicated relationships between historical and future volatility.

6. **Changing market conditions:** The relationship between historical and future volatility may evolve over time. A single training period and testing period cannot capture every possible market environment.

## Conclusion

This project investigates whether historical market volatility predicts future volatility equally well across calm and turbulent regimes and whether this relationship changes with the forecasting horizon.

The exploratory analysis finds stronger relationships between historical and future volatility during turbulent markets. However, the out-of-sample results show that stronger correlations do not necessarily produce better forecasts. Simple regime-specific averages generally perform competitively, and linear regression does not consistently improve forecasting accuracy.

The findings highlight the importance of considering market conditions and forecasting horizons when evaluating volatility predictability. They also demonstrate that more complicated forecasting models do not necessarily outperform simpler alternatives.

---

## Repository Structure

```text
volatility-predictability/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── figures/
│
├── notebooks/
│
├── reports/
│
├── src/
│   ├── data/
│   │   ├── price_fetcher.py
│   │   └── return_calculator.py
│   │
│   ├── volatility/
│   │   ├── realized_volatility.py
│   │   ├── plot_volatility.py
│   │   ├── classify_regimes.py
│   │   └── future_volatility.py
│   │
│   └── analysis/
│       ├── prepare_dataset.py
│       ├── regime_comparison.py
│       ├── correlation_analysis.py
│       ├── regression_analysis.py
│       ├── out_of_sample.py
│       ├── plot_out_of_sample.py
│       └── plot_threshold_robustness.py
│
├── requirements.txt
└── README.md
```
## AI-Assisted Development

AI tools were incorporated throughout the development of this project to support the programming, research, and analytical processes. They were used to assist with code development, explain programming concepts, troubleshoot implementation issues, and explore alternative approaches to data analysis and statistical modeling.

The development process was iterative: AI-generated suggestions were reviewed, tested, and refined to ensure that the resulting implementation was consistent with the project's research objectives and methodological assumptions. Particular attention was given to understanding the underlying calculations, evaluating model performance, and identifying potential limitations in the analysis.

This approach provided an opportunity to explore the practical role of AI in quantitative research and software development while emphasizing the importance of critical thinking, independent reasoning, and validation of computational results.

## Tools and Technologies

- Python
- pandas
- NumPy
- Matplotlib
- seaborn
- yfinance
- scikit-learn
- SciPy

## Reproducibility

To reproduce the analysis:

1. Clone the repository.
2. Install the required Python dependencies.
3. Run the scripts in `src/data/`, `src/volatility/`, and `src/analysis/` in the appropriate order.

The scripts save intermediate datasets, analysis results, and figures within the repository's `data/`, `reports/`, and `figures/` directories.