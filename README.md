# Advanced Mutual Fund Analytics

## Project Overview

This project performs advanced analytics on mutual fund and investor datasets using Python, Pandas, NumPy, and Matplotlib. It provides comprehensive risk analysis, investor behavior analysis, portfolio concentration metrics, and a simple recommendation engine.

---

## Objectives

* Calculate Historical Value at Risk (VaR) and Conditional Value at Risk (CVaR) for all mutual fund schemes.
* Analyze rolling Sharpe Ratio performance over time.
* Perform investor cohort analysis based on first investment year.
* Identify investors with irregular SIP payments.
* Recommend mutual funds based on investor risk appetite.
* Measure portfolio concentration using the Herfindahl-Hirschman Index (HHI).
* Summarize key findings through advanced analytical insights.

---

## Features

### 1. Historical VaR & CVaR

* Calculates 95% Historical Value at Risk.
* Computes Conditional Value at Risk (Expected Shortfall).
* Generates results for all 40 mutual fund schemes.
* Saves results to **var_cvar_report.csv**.

---

### 2. Rolling 90-Day Sharpe Ratio

* Computes

```
Rolling Mean / Rolling Standard Deviation × √252
```

* Uses a 90-day rolling window.
* Visualizes performance for five selected funds.
* Saves chart as:

```
rolling_sharpe_chart.png
```

---

### 3. Investor Cohort Analysis

Groups investors by their first transaction year.

Calculates:

* Average SIP Amount
* Total Investment
* Most Preferred Fund

Provides insights into long-term investor behavior.

---

### 4. SIP Continuity Analysis

For investors having six or more SIP transactions:

* Calculates average gap between SIP dates.
* Flags investors whose average gap exceeds **35 days**.

Status:

* Healthy
* At-Risk

---

### 5. Mutual Fund Recommendation System

Input:

```
Risk Appetite
```

Options:

* Low
* Moderate
* High

Output:

* Top 3 funds
* Ranked using Sharpe Ratio
* Filtered by matching Risk Grade

---

### 6. Sector Concentration Analysis (HHI)

Calculates

```
HHI = Σ(weight²)
```

for every equity fund.

Higher HHI indicates:

* Greater concentration
* Lower diversification

Lower HHI indicates:

* Better diversification

---

### 7. Advanced Insights

The notebook concludes with five analytical observations covering:

* Funds with the highest VaR
* Funds with the highest CVaR
* Best-performing Sharpe Ratio funds
* Investor cohorts contributing the highest investments
* SIP continuity rate and percentage of at-risk investors

---

## Project Structure

```
project/
│── Advanced_Analytics.ipynb
│── recommender.py
│── var_cvar_report.csv
│── rolling_sharpe_chart.png
│── README.md
│── requirements.txt
│── data/
│     ├── nav_history.csv
│     ├── transactions.csv
│     ├── funds.csv
│     └── holdings.csv
```

---

## Technologies Used

* Python 3.x
* Pandas
* NumPy
* Matplotlib
* Jupyter Notebook

---

## Installation

Install required packages:

```bash
pip install -r requirements.txt
```

or

```bash
pip install pandas numpy matplotlib jupyter
```

---

## Running the Project

Launch Jupyter Notebook:

```bash
jupyter notebook
```

Open:

```
Advanced_Analytics.ipynb
```

To run the recommendation engine:

```bash
python recommender.py
```

---

## Output Files

| File                     | Description                                  |
| ------------------------ | -------------------------------------------- |
| Advanced_Analytics.ipynb | Complete advanced analytics notebook         |
| var_cvar_report.csv      | Historical VaR and CVaR report               |
| rolling_sharpe_chart.png | 90-Day Rolling Sharpe Ratio visualization    |
| recommender.py           | Risk-based mutual fund recommendation engine |

---

## Key Metrics

* Historical VaR (95%)
* Conditional VaR (CVaR)
* Rolling Sharpe Ratio
* Investor Cohort Statistics
* SIP Continuity Rate
* At-Risk Investor Detection
* Sector HHI Concentration Index
* Risk-Based Fund Recommendation

---

## Expected Outcomes

This project enables investors and analysts to:

* Evaluate downside investment risk.
* Compare fund performance using risk-adjusted returns.
* Understand investor investment patterns.
* Detect irregular SIP behavior.
* Assess portfolio diversification.
* Receive personalized fund recommendations based on risk profile.

---

## Author

**Manish Patidar**

Artificial Intelligence & Data Analytics Enthusiast
