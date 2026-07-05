"""Generate synthetic financial data for NovaTech Manufacturing GmbH (fictional target)."""
import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)
MONTHS = pd.date_range("2020-01", "2024-12", freq="MS")

# === P&L Data ===
base_revenue = np.linspace(3_800_000, 5_200_000, len(MONTHS))
seasonality = 1 + 0.08 * np.sin(2 * np.pi * np.arange(len(MONTHS)) / 12 - 1)
noise = np.random.normal(1, 0.02, len(MONTHS))
revenue = base_revenue * seasonality * noise
revenue[:6] *= 0.88  # COVID dip early 2020

cogs_pct = np.random.uniform(0.58, 0.63, len(MONTHS))
gross_profit = revenue * (1 - cogs_pct)

opex_base = revenue * np.random.uniform(0.18, 0.22, len(MONTHS))
# One-time items: restructuring 2021-Q1, asset sale gain 2022-Q3, legal settlement 2023-Q2
one_time = np.zeros(len(MONTHS))
one_time[12:15] += np.random.uniform(180_000, 220_000, 3)   # restructuring charge
one_time[30] -= 420_000                                       # asset sale gain (negative = income)
one_time[40] += 310_000                                       # legal settlement

ebitda_reported = gross_profit - opex_base - one_time
ebitda_underlying = gross_profit - opex_base
depreciation = revenue * np.random.uniform(0.03, 0.04, len(MONTHS))
ebit = ebitda_reported - depreciation

pl = pd.DataFrame({
    "month": MONTHS,
    "revenue": revenue.round(2),
    "cogs": (revenue * cogs_pct).round(2),
    "gross_profit": gross_profit.round(2),
    "opex": opex_base.round(2),
    "one_time_items": one_time.round(2),
    "ebitda_reported": ebitda_reported.round(2),
    "ebitda_underlying": ebitda_underlying.round(2),
    "depreciation": depreciation.round(2),
    "ebit": ebit.round(2),
})
pl.to_csv("data/pl_monthly.csv", index=False)
print(f"P&L: {len(pl)} rows")

# === Customer Revenue Data ===
n_customers = 180
customer_ids = [f"CUST_{i:04d}" for i in range(1, n_customers + 1)]
# Pareto: top 10 customers = ~45% of revenue
weights = np.concatenate([
    np.random.uniform(0.03, 0.06, 10),   # top 10
    np.random.uniform(0.003, 0.015, 40), # mid tier
    np.random.uniform(0.001, 0.005, 130) # long tail
])
weights /= weights.sum()

rows = []
for m in MONTHS:
    yr_rev = pl.loc[pl["month"] == m, "revenue"].values[0]
    for cid, w in zip(customer_ids, weights):
        noise_c = np.random.normal(1, 0.08)
        rows.append({"month": m, "customer_id": cid, "revenue": max(0, yr_rev * w * noise_c)})

customers = pd.DataFrame(rows)
customers["revenue"] = customers["revenue"].round(2)
customers.to_csv("data/customer_revenue.csv", index=False)
print(f"Customer revenue: {len(customers)} rows")

# === Working Capital Data ===
ar = revenue * np.random.uniform(0.11, 0.16, len(MONTHS))   # AR ~45-60 DSO
inventory = revenue * np.random.uniform(0.09, 0.13, len(MONTHS))
ap = (revenue * cogs_pct) * np.random.uniform(0.07, 0.11, len(MONTHS))

wc = pd.DataFrame({
    "month": MONTHS,
    "revenue": revenue.round(2),
    "cogs": (revenue * cogs_pct).round(2),
    "accounts_receivable": ar.round(2),
    "inventory": inventory.round(2),
    "accounts_payable": ap.round(2),
    "nwc": (ar + inventory - ap).round(2),
    "dso": ((ar / (revenue / 30))).round(1),
    "dio": ((inventory / ((revenue * cogs_pct) / 30))).round(1),
    "dpo": ((ap / ((revenue * cogs_pct) / 30))).round(1),
})
wc.to_csv("data/working_capital.csv", index=False)
print(f"Working capital: {len(wc)} rows")

# === Vendor/Supplier Data ===
n_vendors = 90
vendor_ids = [f"VEND_{i:04d}" for i in range(1, n_vendors + 1)]
v_weights = np.concatenate([
    np.random.uniform(0.06, 0.10, 5),
    np.random.uniform(0.01, 0.04, 25),
    np.random.uniform(0.002, 0.008, 60),
])
v_weights /= v_weights.sum()

vrows = []
for m in MONTHS:
    yr_cogs = pl.loc[pl["month"] == m, "cogs"].values[0]
    for vid, w in zip(vendor_ids, v_weights):
        noise_v = np.random.normal(1, 0.06)
        vrows.append({"month": m, "vendor_id": vid, "spend": max(0, yr_cogs * w * noise_v)})

vendors = pd.DataFrame(vrows)
vendors["spend"] = vendors["spend"].round(2)
vendors.to_csv("data/vendor_spend.csv", index=False)
print(f"Vendor spend: {len(vendors)} rows")
print("All data generated.")
