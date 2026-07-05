# M&A Due Diligence Analytics — Transaction Advisory

A Python-based financial due diligence toolkit simulating the core data analytics work performed in **Transaction Advisory / Quality of Earnings** engagements.

Built to demonstrate applied transaction analytics skills: financial data assessment, EBITDA normalisation, working capital analysis, and concentration risk flagging — the core analytical work in M&A due diligence.

---

## What It Does

| Module | Analysis | Output |
|---|---|---|
| `qoe_analysis.py` | Quality of Earnings — strips one-time items, compares reported vs underlying EBITDA | `outputs/qoe_bridge.png` |
| `revenue_bridge.py` | Revenue waterfall (YoY bridge) + growth rate trend | `outputs/revenue_bridge.png` |
| `working_capital.py` | DSO, DPO, DIO trends + NWC seasonality + Cash Conversion Cycle | `outputs/working_capital.png` |
| `concentration_risk.py` | Customer & vendor top-10 concentration, dependency flags | `outputs/concentration_risk.png` |

---

## Target Company: NovaTech Manufacturing GmbH (fictional)

Synthetic 5-year dataset (2020–2024) modelling:
- Monthly P&L with embedded one-time items (restructuring, asset sale, legal settlement)
- 180 customers with realistic Pareto revenue distribution
- 90 vendors with realistic spend concentration
- Working capital with seasonal patterns

---

## Deal Memo Output (LTM)

```
LTM Revenue:              €60.9M
LTM Gross Profit:         €24.0M  (39.4% margin)
LTM EBITDA (reported):    €11.6M  (19.0% margin)
LTM EBITDA (underlying):  €11.6M  (19.1% margin)
Avg DSO:                  ~44 days
Avg DIO:                  ~52 days
Avg DPO:                  ~32 days
Cash Conversion Cycle:    ~64 days
Avg NWC:                  €6.8M
```

---

## Stack

- Python (Pandas, NumPy, Matplotlib)
- Synthetic data generated via `generate_data.py`

## Run

```bash
pip install pandas numpy matplotlib
python main.py
```

---

## Skills Demonstrated

- Quality of Earnings (QoE) analysis and EBITDA normalisation
- Revenue bridge / waterfall construction
- Working capital KPI calculation (DSO, DPO, DIO, CCC)
- NWC seasonality and peg estimation
- Customer and vendor concentration risk flagging
- Financial dataset assessment and structured deal memo output
