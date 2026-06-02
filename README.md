# Fusion breakeven promise drift

This repo contains a chart and source dataset for comparing public fusion breakeven target claims over time.

![Fusion breakeven promise drift](figures/fusion_breakeven_drift_4x3.png)

## What the chart shows

Each line shows how far away a company's promised breakeven target was at the time the public claim was made.

- **Y-axis:** years away at time of claim
- **Diagonal grid:** fixed target year
- **Horizontal grid:** years away
- **Marker shape:** the company's breakeven definition

The chart excludes first-plasma claims. ITER is omitted from the plotted y-axis; its fusion-operations target has held at 2035.

## Included companies

The plotted dataset includes companies/projects with at least two public target statements across multiple years:

- Commonwealth Fusion Systems
- General Fusion
- Helion
- TAE Technologies
- Zap Energy

## Data policy

For each company/year, the dataset keeps the lowest/earliest breakeven-like target year when multiple public claims exist. The intent is to track public promise drift, not to rank technical credibility.

Zap Energy is included only with target statements. Later neutron-yield or fusion-reaction progress statements are not encoded as breakeven achievements.

## Files

```text
data/fusion_breakeven_drift.csv     Main plotted dataset
data/sources_table.csv              Compact source table
figures/fusion_breakeven_drift_4x3.png
figures/fusion_breakeven_drift_4x3.pdf
figures/fusion_breakeven_drift_4x3.svg
scripts/make_chart.py               Rebuilds the chart from the CSV
requirements.txt                    Minimal Python dependencies
```

## Reproduce

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/make_chart.py
```

Outputs will be written to `figures/`.

## Notes

This is a working public-claims dataset, not a comprehensive technical audit of fusion programs. Definitions differ across companies, which is why marker shapes distinguish net electricity, fusion/thermal gain, plasma Q, and Q-adjacent claims.
