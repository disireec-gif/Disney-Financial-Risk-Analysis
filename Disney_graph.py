import matplotlib.pyplot as plt
import pandas as pd

# -----------------------------
# Quarter Financial Base Numbers
# -----------------------------

base_sales = 7649
base_net_income = 2247
base_retained_earnings = 62393
dividend_payout_ratio = 0.40

# -----------------------------
# Growth Scenarios
# -----------------------------
lower_growth_rate = 0.02
higher_growth_rate = 0.10

lower_sales = base_sales * (1 + lower_growth_rate)
lower_net_income = base_net_income * (1 + lower_growth_rate)
lower_dividends = lower_net_income * dividend_payout_ratio
lower_retained_earnings = base_retained_earnings + (lower_net_income - lower_dividends)

higher_sales = base_sales * (1 + higher_growth_rate)
higher_net_income = base_net_income * (1 + higher_growth_rate)
higher_dividends = higher_net_income * dividend_payout_ratio
higher_retained_earnings = base_retained_earnings + (higher_net_income - higher_dividends)

data = {
    "Scenario": ["Lower Growth (2%)", "Higher Growth (10%)"],
    "Sales": [lower_sales, higher_sales],
    "Net Income": [lower_net_income, higher_net_income],
    "Dividends": [lower_dividends, higher_dividends],
    "Ending Retained Earnings": [lower_retained_earnings, higher_retained_earnings]
}

df = pd.DataFrame(data)

plt.figure(figsize=(12, 7))
df.set_index("Scenario").plot(kind="bar", figsize=(12, 7))

plt.title("Disney Growth Scenario Comparison (Quarter Numbers)", fontsize=16)
plt.ylabel("Millions of Dollars", fontsize=14)
plt.xticks(rotation=0)
plt.legend(title="Financial Metrics")
plt.grid(axis="y", linestyle="--", alpha=0.7)

plt.tight_layout()
plt.show()
