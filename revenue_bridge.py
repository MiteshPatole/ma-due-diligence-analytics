"""Revenue Bridge — waterfall chart breaking YoY revenue movement by driver."""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

def run(save_path="outputs/revenue_bridge.png"):
    pl = pd.read_csv("data/pl_monthly.csv", parse_dates=["month"])
    cust = pd.read_csv("data/customer_revenue.csv", parse_dates=["month"])

    annual_rev = pl.groupby(pl["month"].dt.year)["revenue"].sum()
    years = sorted(annual_rev.index)

    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    fig.patch.set_facecolor("#0f1923")
    for ax in axes:
        ax.set_facecolor("#162030")

    # Waterfall chart: 2020 → 2024
    base = annual_rev[years[0]]
    labels = [str(years[0])]
    values = [base]
    running = base
    deltas = []
    for y in years[1:]:
        d = annual_rev[y] - annual_rev[y-1]
        deltas.append(d)
        running += d
        labels.append(f"Δ{y}")
        values.append(running)
    labels.append(str(years[-1]) + "\n(final)")
    values.append(annual_rev[years[-1]])

    ax = axes[0]
    bottoms, bar_vals, colors = [], [], []
    running = 0
    for i, (lbl, val) in enumerate(zip(labels, values)):
        if i == 0 or i == len(labels) - 1:
            bottoms.append(0); bar_vals.append(val)
            colors.append("#5ad1e8")
        else:
            d = deltas[i-1]
            prev = values[i-1] - d if i > 1 else values[0]
            bottoms.append(min(prev, values[i-1]))
            bar_vals.append(abs(d))
            colors.append("#5adb8a" if d >= 0 else "#e85a5a")

    bars = ax.bar(labels, bar_vals, bottom=bottoms, color=colors, alpha=0.88, width=0.6)
    for bar, bval, bot in zip(bars, bar_vals, bottoms):
        mid = bot + bval / 2
        ax.text(bar.get_x() + bar.get_width()/2, mid,
                f"€{(bot+bval)/1e6:.1f}M", ha="center", va="center",
                color="white", fontsize=8, fontweight="bold")

    ax.set_title("Revenue Bridge 2020 → 2024 (€M)", color="white", fontsize=11, pad=10)
    ax.tick_params(colors="#aac8e0"); ax.spines[:].set_color("#2a3f55")
    patches = [mpatches.Patch(color="#5adb8a", label="Growth"),
               mpatches.Patch(color="#e85a5a", label="Decline"),
               mpatches.Patch(color="#5ad1e8", label="Absolute")]
    ax.legend(handles=patches, facecolor="#0f1923", labelcolor="white", fontsize=8)
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"€{x/1e6:.0f}M"))

    # YoY growth rate line chart
    ax2 = axes[1]
    yoy = [(annual_rev[y] - annual_rev[y-1]) / annual_rev[y-1] * 100 for y in years[1:]]
    yr_labels = [str(y) for y in years[1:]]
    bars2 = ax2.bar(yr_labels, yoy,
                    color=["#5adb8a" if v >= 0 else "#e85a5a" for v in yoy], alpha=0.85)
    ax2.axhline(0, color="#aac8e0", linewidth=0.8, linestyle="--")
    ax2.set_title("Year-on-Year Revenue Growth (%)", color="white", fontsize=11, pad=10)
    ax2.tick_params(colors="#aac8e0"); ax2.spines[:].set_color("#2a3f55")
    ax2.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x:.1f}%"))
    for bar, v in zip(bars2, yoy):
        ax2.text(bar.get_x() + bar.get_width()/2,
                 v + (0.3 if v >= 0 else -0.8),
                 f"{v:+.1f}%", ha="center", color="white", fontsize=9, fontweight="bold")

    plt.suptitle("Revenue Analysis — NovaTech Manufacturing GmbH",
                 color="white", fontsize=13, fontweight="bold", y=1.01)
    plt.tight_layout()
    plt.savefig(save_path, dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close()
    print(f"Revenue bridge saved: {save_path}")

if __name__ == "__main__":
    run()
