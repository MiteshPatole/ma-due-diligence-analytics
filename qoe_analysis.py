"""Quality of Earnings (QoE) — normalize EBITDA by stripping one-time items."""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import numpy as np

def run(save_path="outputs/qoe_bridge.png"):
    pl = pd.read_csv("data/pl_monthly.csv", parse_dates=["month"])
    annual = pl.groupby(pl["month"].dt.year).agg(
        revenue=("revenue", "sum"),
        gross_profit=("gross_profit", "sum"),
        ebitda_reported=("ebitda_reported", "sum"),
        ebitda_underlying=("ebitda_underlying", "sum"),
        one_time_items=("one_time_items", "sum"),
    ).reset_index().rename(columns={"month": "year"})

    annual["gp_margin"] = (annual["gross_profit"] / annual["revenue"] * 100).round(1)
    annual["ebitda_reported_margin"] = (annual["ebitda_reported"] / annual["revenue"] * 100).round(1)
    annual["ebitda_underlying_margin"] = (annual["ebitda_underlying"] / annual["revenue"] * 100).round(1)

    fig, axes = plt.subplots(1, 2, figsize=(13, 5))
    fig.patch.set_facecolor("#0f1923")
    for ax in axes:
        ax.set_facecolor("#162030")

    years = annual["year"].astype(str)
    x = np.arange(len(years))
    w = 0.32

    ax = axes[0]
    b1 = ax.bar(x - w/2, annual["ebitda_underlying"] / 1e6, w, label="Underlying EBITDA", color="#5ad1e8", alpha=0.9)
    b2 = ax.bar(x + w/2, annual["ebitda_reported"] / 1e6, w, label="Reported EBITDA", color="#e85ad1", alpha=0.9)
    ax.set_title("Reported vs Underlying EBITDA (€M)", color="white", fontsize=11, pad=10)
    ax.set_xticks(x); ax.set_xticklabels(years, color="#aac8e0")
    ax.yaxis.set_major_formatter(mtick.FormatStrFormatter("€%.1fM"))
    ax.tick_params(colors="#aac8e0"); ax.spines[:].set_color("#2a3f55")
    ax.legend(facecolor="#0f1923", labelcolor="white", fontsize=8)
    ax.yaxis.label.set_color("white")
    for bar in list(b1) + list(b2):
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + 0.02, f"€{h:.1f}M",
                ha="center", va="bottom", color="white", fontsize=7)

    ax2 = axes[1]
    ax2.plot(years, annual["ebitda_underlying_margin"], "o-", color="#5ad1e8",
             linewidth=2, markersize=6, label="Underlying EBITDA %")
    ax2.plot(years, annual["ebitda_reported_margin"], "s--", color="#e85ad1",
             linewidth=2, markersize=6, label="Reported EBITDA %")
    ax2.fill_between(years, annual["ebitda_reported_margin"], annual["ebitda_underlying_margin"],
                     alpha=0.15, color="#5ad1e8")
    ax2.set_title("EBITDA Margin: Reported vs Underlying (%)", color="white", fontsize=11, pad=10)
    ax2.yaxis.set_major_formatter(mtick.PercentFormatter())
    ax2.tick_params(colors="#aac8e0"); ax2.spines[:].set_color("#2a3f55")
    ax2.legend(facecolor="#0f1923", labelcolor="white", fontsize=8)
    for i, (u, r) in enumerate(zip(annual["ebitda_underlying_margin"], annual["ebitda_reported_margin"])):
        ax2.annotate(f"{u:.1f}%", (years[i], u), textcoords="offset points",
                     xytext=(0, 8), ha="center", color="#5ad1e8", fontsize=8)

    # One-time items table
    ot_text = "One-Time Adjustments:\n" + "\n".join(
        f"  {r.year}: {'+' if r.one_time_items>0 else ''}€{r.one_time_items/1e3:.0f}k"
        for _, r in annual.iterrows() if abs(r.one_time_items) > 1000
    )
    fig.text(0.5, 0.01, ot_text, ha="center", color="#aac8e0", fontsize=8,
             bbox=dict(facecolor="#162030", edgecolor="#2a3f55", boxstyle="round,pad=0.4"))

    plt.suptitle("Quality of Earnings Analysis — NovaTech Manufacturing GmbH",
                 color="white", fontsize=13, fontweight="bold", y=1.01)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close()
    print(f"QoE chart saved: {save_path}")
    return annual

if __name__ == "__main__":
    run()
