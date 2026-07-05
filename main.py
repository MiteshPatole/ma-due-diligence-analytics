"""Main runner — generates all data and outputs for M&A due diligence analysis."""
import generate_data
import qoe_analysis
import revenue_bridge
import working_capital
import concentration_risk
import pandas as pd

print("=" * 55)
print("M&A Due Diligence Analytics — NovaTech Manufacturing GmbH")
print("=" * 55)

print("\n[1/5] Generating synthetic financial data...")
import generate_data  # runs on import

print("\n[2/5] Quality of Earnings analysis...")
annual = qoe_analysis.run()

print("\n[3/5] Revenue bridge & growth analysis...")
revenue_bridge.run()

print("\n[4/5] Working capital analysis...")
working_capital.run()

print("\n[5/5] Concentration risk analysis...")
concentration_risk.run()

# === Deal Memo Summary ===
pl = pd.read_csv("data/pl_monthly.csv", parse_dates=["month"])
wc = pd.read_csv("data/working_capital.csv", parse_dates=["month"])
ltm = pl[pl["month"] >= pl["month"].max() - pd.DateOffset(months=11)]
ltm_wc = wc[wc["month"] >= wc["month"].max() - pd.DateOffset(months=11)]

print("\n" + "=" * 55)
print("DEAL MEMO SUMMARY — LTM (Last Twelve Months)")
print("=" * 55)
print(f"  LTM Revenue:              €{ltm['revenue'].sum()/1e6:.1f}M")
print(f"  LTM Gross Profit:         €{ltm['gross_profit'].sum()/1e6:.1f}M  "
      f"({ltm['gross_profit'].sum()/ltm['revenue'].sum()*100:.1f}% margin)")
print(f"  LTM EBITDA (reported):    €{ltm['ebitda_reported'].sum()/1e6:.1f}M  "
      f"({ltm['ebitda_reported'].sum()/ltm['revenue'].sum()*100:.1f}% margin)")
print(f"  LTM EBITDA (underlying):  €{ltm['ebitda_underlying'].sum()/1e6:.1f}M  "
      f"({ltm['ebitda_underlying'].sum()/ltm['revenue'].sum()*100:.1f}% margin)")
print(f"  Total One-Time Items:     €{ltm['one_time_items'].sum()/1e3:.0f}k")
print(f"  Avg DSO:                  {ltm_wc['dso'].mean():.1f} days")
print(f"  Avg DIO:                  {ltm_wc['dio'].mean():.1f} days")
print(f"  Avg DPO:                  {ltm_wc['dpo'].mean():.1f} days")
print(f"  Cash Conversion Cycle:    "
      f"{(ltm_wc['dso']+ltm_wc['dio']-ltm_wc['dpo']).mean():.1f} days")
print(f"  Avg NWC:                  €{ltm_wc['nwc'].mean()/1e6:.1f}M")
print("=" * 55)
print("\nAll outputs saved to outputs/")
