"""
Mutual Fund Recommendation Engine
==================================
Recommends top 3 mutual funds based on investor's risk appetite.
Funds are ranked by Sharpe Ratio and filtered by matching Risk Grade.

Usage:
    python recommender.py

Author: Manish Patidar
"""

import pandas as pd
import numpy as np
import os

# ─── Configuration ───────────────────────────────────────────────
DATA_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")
RISK_FREE_RATE = 0.065  # ~6.5% annual (Indian T-Bill proxy)


def load_data():
    """Load fund master data and NAV history."""
    funds = pd.read_csv(os.path.join(DATA_DIR, "funds.csv"))
    nav = pd.read_csv(os.path.join(DATA_DIR, "nav_history.csv"))
    nav["date"] = pd.to_datetime(nav["date"])
    return funds, nav


def compute_sharpe_ratios(funds, nav):
    """
    Compute annualized Sharpe Ratio for each fund.
    
    Sharpe Ratio = (Annualized Return - Risk Free Rate) / Annualized Volatility
    """
    sharpe_data = []

    for fid in funds["fund_id"].unique():
        fund_nav = nav[nav["fund_id"] == fid].sort_values("date")
        if len(fund_nav) < 30:
            continue

        # Daily returns
        daily_returns = fund_nav["nav"].pct_change().dropna()

        # Annualized metrics
        annual_return = daily_returns.mean() * 252
        annual_vol = daily_returns.std() * np.sqrt(252)

        if annual_vol == 0:
            sharpe = 0
        else:
            sharpe = (annual_return - RISK_FREE_RATE) / annual_vol

        sharpe_data.append({
            "fund_id": fid,
            "annualized_return": round(annual_return * 100, 2),
            "annualized_volatility": round(annual_vol * 100, 2),
            "sharpe_ratio": round(sharpe, 4),
        })

    return pd.DataFrame(sharpe_data)


def recommend_funds(risk_appetite, funds, sharpe_df, top_n=3):
    """
    Recommend top N funds based on risk appetite.
    
    Parameters
    ----------
    risk_appetite : str
        One of 'Low', 'Moderate', 'High'
    funds : pd.DataFrame
        Fund master data
    sharpe_df : pd.DataFrame
        Sharpe ratio data for each fund
    top_n : int
        Number of funds to recommend (default: 3)
    
    Returns
    -------
    pd.DataFrame
        Top N recommended funds with details
    """
    # Merge funds with Sharpe data
    merged = funds.merge(sharpe_df, on="fund_id")

    # Filter by risk grade
    filtered = merged[merged["risk_grade"] == risk_appetite]

    if filtered.empty:
        print(f"\n⚠️  No funds found for risk appetite: {risk_appetite}")
        return pd.DataFrame()

    # Rank by Sharpe Ratio (descending)
    top_funds = filtered.nlargest(top_n, "sharpe_ratio")

    return top_funds[[
        "fund_name", "category", "risk_grade", "amc",
        "annualized_return", "annualized_volatility", "sharpe_ratio"
    ]]


def display_recommendations(recommendations, risk_appetite):
    """Display formatted fund recommendations."""
    print("\n" + "=" * 70)
    print(f"  🏦 MUTUAL FUND RECOMMENDATIONS — Risk Appetite: {risk_appetite.upper()}")
    print("=" * 70)

    if recommendations.empty:
        return

    for rank, (_, row) in enumerate(recommendations.iterrows(), 1):
        print(f"\n  🏅 Rank #{rank}")
        print(f"  ├── Fund Name       : {row['fund_name']}")
        print(f"  ├── Category        : {row['category']}")
        print(f"  ├── AMC             : {row['amc']}")
        print(f"  ├── Annual Return   : {row['annualized_return']:.2f}%")
        print(f"  ├── Annual Volatility: {row['annualized_volatility']:.2f}%")
        print(f"  └── Sharpe Ratio    : {row['sharpe_ratio']:.4f}")

    print("\n" + "-" * 70)
    print("  💡 Higher Sharpe Ratio = Better risk-adjusted returns")
    print("=" * 70)


def main():
    """Main execution: interactive recommendation engine."""
    print("\n" + "=" * 70)
    print("  📊 MUTUAL FUND RECOMMENDATION ENGINE")
    print("  Based on Risk-Adjusted Performance (Sharpe Ratio)")
    print("=" * 70)

    # Load data
    funds, nav = load_data()
    print(f"\n  ✅ Loaded {len(funds)} funds and {len(nav):,} NAV records")

    # Compute Sharpe Ratios
    sharpe_df = compute_sharpe_ratios(funds, nav)
    print(f"  ✅ Computed Sharpe Ratios for {len(sharpe_df)} funds")

    # Interactive input
    while True:
        print("\n  Select your Risk Appetite:")
        print("  1. Low      (Debt & Index funds)")
        print("  2. Moderate (Large Cap & Balanced funds)")
        print("  3. High     (Mid Cap, Small Cap & Sectoral funds)")
        print("  4. Exit")

        choice = input("\n  Enter choice (1/2/3/4): ").strip()

        risk_map = {"1": "Low", "2": "Moderate", "3": "High"}

        if choice == "4":
            print("\n  👋 Thank you for using the Mutual Fund Recommender!")
            break
        elif choice in risk_map:
            risk_appetite = risk_map[choice]
            recommendations = recommend_funds(risk_appetite, funds, sharpe_df)
            display_recommendations(recommendations, risk_appetite)
        else:
            print("\n  ❌ Invalid choice. Please enter 1, 2, 3, or 4.")


if __name__ == "__main__":
    main()
