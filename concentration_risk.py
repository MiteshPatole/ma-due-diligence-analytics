"""Customer & Vendor Concentration Risk — top-10 dependency analysis."""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

def run(save_path="outputs/concentration_risk.png"):
    cust = pd.read_csv("data/customer_revenue.csv", parse_dates=["month"])
    vend = pd.read_csv("data/vendor_spend.csv", parse_dates=["month"])

    # LTM (last 12 months)
    ltm_cutoff = cust["month"].max() - pd.DateOffset(months=11)
    c_ltm = cust[cust["month"] >= ltm_cutoff].groupby("customer_id")["revenue"].sum()
    v_ltm = vend[vend["month"] >= ltm_cutoff].groupby("vendor_id")["spend"].sum()

    c_sorted = c_ltm.sort_values(ascending=False)
    v_sorted = v_ltm.sort_values(ascending=False)
    c_pct = (c_sorted / c_sorted.sum() * 100).cumsum()
    v_pct = (v_sorted / v_sorted.sum() * 100).cumsum()

    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    fig.patch.set_facecolor("#0f1923")
    for ax in axes:
        ax.set_facecolor("#162030")
        ax.tick_params(colors="#aac8e0")
        ax.spines[:].set_color("#2a3f55")

    # Customer concentration
    ax = axes[0]
    top10_c = c_sorted.head(10)
    rest_c = c_sorted.iloc[10:].sum()
    labels_c = [f"CUST_{i+1:02d}" for i in range(10)] + ["Other\n(170)"]
    vals_c = list(top10_c.values) + [rest_c]
    colors_c = ["#5ad1e8"] * 10 + ["#555f6d"]
    bars = ax.barh(labels_c[::-1], [v/1e6 for v in vals_c[::-1]],
                   color=colors_c[::-1], alpha=0.88)
    top10_pct = top10_c.sum() / c_sorted.sum() * 100
    ax.set_title(f"Customer Concentration — LTM\nTop 10 = {top10_pct:.1f}% of Revenue",
                 color="white", fontsize=10)
    ax.set_xlabel("Revenue (€M)", color="#aac8e0")
    ax.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"€{x:.1f}M"))
    for bar, val in zip(bars, [v/1e6 for v in vals_c[::-1]]):
        ax.text(val + 0.01, bar.get_y() + bar.get_height()/2,
                f"€{val:.2f}M", va="center", color="white", fontsize=7)
    # Risk flag
    if top10_pct > 40:
        ax.text(0.98, 0.02, "⚠ Concentration Risk", transform=ax.transAxes,
                ha="right", color="#e8c45a", fontsize=9, fontweight="bold")

    # Vendor concentration
    ax2 = axes[1]
    top10_v = v_sorted.head(10)
    rest_v = v_sorted.iloc[10:].sum()
    labels_v = [f"VEND_{i+1:02d}" for i in range(10)] + ["Other\n(80)"]
    vals_v = list(top10_v.values) + [rest_v]
    colors_v = ["#e85ad1"] * 10 + ["#555f6d"]
    bars2 = ax2.barh(labels_v[::-1], [v/1e6 for v in vals_v[::-1]],
                     color=colors_v[::-1], alpha=0.88)
    top10_pct_v = top10_v.sum() / v_sorted.sum() * 100
    ax2.set_title(f"Vendor Concentration — LTM\nTop 10 = {top10_pct_v:.1f}% of Spend",
                  color="white", fontsize=10)
    ax2.set_xlabel("Spend (€M)", color="#aac8e0")
    ax2.xaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"€{x:.1f}M"))
    for bar, val in zip(bars2, [v/1e6 for v in vals_v[::-1]]):
        ax2.text(val + 0.005, bar.get_y() + bar.get_height()/2,
                 f"€{val:.2f}M", va="center", color="white", fontsize=7)

    plt.suptitle("Concentration Risk Analysis — NovaTech Manufacturing GmbH",
                 color="white", fontsize=13, fontweight="bold", y=1.01)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close()
    print(f"Concentration risk chart saved: {save_path}")

if __name__ == "__main__":
    run()
