"""Working Capital Analysis — DSO, DPO, DIO trends + NWC seasonality."""
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick

def run(save_path="outputs/working_capital.png"):
    wc = pd.read_csv("data/working_capital.csv", parse_dates=["month"])
    wc["year"] = wc["month"].dt.year
    wc["month_label"] = wc["month"].dt.strftime("%b %y")

    fig, axes = plt.subplots(2, 2, figsize=(14, 9))
    fig.patch.set_facecolor("#0f1923")
    for ax in axes.flat:
        ax.set_facecolor("#162030")
        ax.tick_params(colors="#aac8e0")
        ax.spines[:].set_color("#2a3f55")

    # DSO trend
    ax = axes[0, 0]
    ax.plot(wc["month"], wc["dso"], color="#5ad1e8", linewidth=1.5)
    ax.fill_between(wc["month"], wc["dso"], alpha=0.15, color="#5ad1e8")
    ax.axhline(wc["dso"].mean(), color="#e85ad1", linewidth=1, linestyle="--",
               label=f"Avg {wc['dso'].mean():.1f} days")
    ax.set_title("Days Sales Outstanding (DSO)", color="white", fontsize=10)
    ax.set_ylabel("Days", color="#aac8e0")
    ax.legend(facecolor="#0f1923", labelcolor="white", fontsize=8)
    ax.annotate(f"LTM: {wc['dso'].iloc[-12:].mean():.1f}d",
                xy=(wc["month"].iloc[-1], wc["dso"].iloc[-1]),
                xytext=(-60, 10), textcoords="offset points",
                color="#5ad1e8", fontsize=9, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color="#5ad1e8"))

    # DPO trend
    ax = axes[0, 1]
    ax.plot(wc["month"], wc["dpo"], color="#e85ad1", linewidth=1.5)
    ax.fill_between(wc["month"], wc["dpo"], alpha=0.15, color="#e85ad1")
    ax.axhline(wc["dpo"].mean(), color="#5ad1e8", linewidth=1, linestyle="--",
               label=f"Avg {wc['dpo'].mean():.1f} days")
    ax.set_title("Days Payable Outstanding (DPO)", color="white", fontsize=10)
    ax.set_ylabel("Days", color="#aac8e0")
    ax.legend(facecolor="#0f1923", labelcolor="white", fontsize=8)

    # DIO trend
    ax = axes[1, 0]
    ax.plot(wc["month"], wc["dio"], color="#5adb8a", linewidth=1.5)
    ax.fill_between(wc["month"], wc["dio"], alpha=0.15, color="#5adb8a")
    ax.axhline(wc["dio"].mean(), color="#e8c45a", linewidth=1, linestyle="--",
               label=f"Avg {wc['dio'].mean():.1f} days")
    ax.set_title("Days Inventory Outstanding (DIO)", color="white", fontsize=10)
    ax.set_ylabel("Days", color="#aac8e0")
    ax.legend(facecolor="#0f1923", labelcolor="white", fontsize=8)

    # NWC as % of revenue — seasonality
    ax = axes[1, 1]
    wc["nwc_pct"] = wc["nwc"] / wc["revenue"] * 100
    monthly_avg = wc.groupby(wc["month"].dt.month)["nwc_pct"].mean()
    month_names = ["Jan","Feb","Mar","Apr","May","Jun","Jul","Aug","Sep","Oct","Nov","Dec"]
    bars = ax.bar(month_names, monthly_avg.values, color="#5ad1e8", alpha=0.8)
    ax.axhline(monthly_avg.mean(), color="#e85ad1", linewidth=1.2, linestyle="--",
               label=f"Avg {monthly_avg.mean():.1f}%")
    ax.set_title("NWC Seasonality (% of Revenue)", color="white", fontsize=10)
    ax.set_ylabel("NWC %", color="#aac8e0")
    ax.yaxis.set_major_formatter(mtick.PercentFormatter())
    ax.legend(facecolor="#0f1923", labelcolor="white", fontsize=8)
    for bar, v in zip(bars, monthly_avg):
        ax.text(bar.get_x() + bar.get_width()/2, v + 0.1, f"{v:.1f}%",
                ha="center", color="white", fontsize=7)

    # Summary stats
    ltm = wc.iloc[-12:]
    summary = (f"LTM Averages  |  DSO: {ltm['dso'].mean():.1f}d  |  "
               f"DIO: {ltm['dio'].mean():.1f}d  |  DPO: {ltm['dpo'].mean():.1f}d  |  "
               f"CCC: {(ltm['dso']+ltm['dio']-ltm['dpo']).mean():.1f}d  |  "
               f"NWC: €{ltm['nwc'].mean()/1e6:.1f}M")
    fig.text(0.5, 0.01, summary, ha="center", color="#aac8e0", fontsize=9,
             bbox=dict(facecolor="#162030", edgecolor="#2a3f55", boxstyle="round,pad=0.4"))

    plt.suptitle("Working Capital Analysis — NovaTech Manufacturing GmbH",
                 color="white", fontsize=13, fontweight="bold")
    plt.tight_layout(rect=[0, 0.05, 1, 1])
    plt.savefig(save_path, dpi=150, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close()
    print(f"Working capital chart saved: {save_path}")

if __name__ == "__main__":
    run()
