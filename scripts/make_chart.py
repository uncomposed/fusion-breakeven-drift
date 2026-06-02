from pathlib import Path
import textwrap

import pandas as pd
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "fusion_breakeven_drift.csv"
FIGURES = ROOT / "figures"
FIGURES.mkdir(exist_ok=True)

df = pd.read_csv(DATA, parse_dates=["statement_date"])

marker_order = [
    ("electricity_gain", "Net electricity", "^"),
    ("thermal_or_fusion_energy_gain", "Fusion/thermal gain", "D"),
    ("plasma_Q", "Plasma Q", "o"),
    ("plasma_Q_adjacent", "Q-adjacent", "s"),
]
markers = {k: m for k, _, m in marker_order}

company_colors = {
    "CFS": "#0072B2",
    "General Fusion": "#D55E00",
    "Helion": "#CC79A7",
    "TAE": "#009E73",
    "Zap Energy": "#E69F00",
}
company_order = ["TAE", "CFS", "General Fusion", "Helion", "Zap Energy"]

fig, ax = plt.subplots(figsize=(12, 9))

x_min, x_max = 2018.7, 2027.55
y_min, y_max = -0.85, 5.25

for y in [0, 1, 2, 3, 4, 5]:
    ax.axhline(y, linestyle="--", linewidth=0.75, alpha=0.20, zorder=0, color="#9aa7b2")

for year in range(2019, 2028):
    ax.plot([year, year], [-0.045, 0.045], color="#777777", linewidth=0.8, alpha=0.42, zorder=1)

ax.set_xlim(x_min, x_max)
ax.set_ylim(y_min, y_max)

for target in range(2021, 2031):
    x1 = max(x_min, target - y_max)
    x2 = min(x_max, target - y_min)
    if x1 >= x2:
        continue

    ax.plot(
        [x1, x2],
        [target - x1, target - x2],
        linestyle="-",
        linewidth=0.78,
        alpha=0.18,
        zorder=0,
        color="#555555",
    )

    label_x = x2 - 0.08
    label_y = target - label_x
    if y_min <= label_y <= y_max:
        ax.text(
            label_x,
            label_y + 0.02,
            f"{target}",
            fontsize=8.4,
            rotation=-45,
            transform_rotates_text=True,
            rotation_mode="anchor",
            alpha=0.58,
            va="bottom",
            ha="right",
            clip_on=False,
            color="#4f4f4f",
        )

label_offsets = {
    "CFS": (-0.38, -0.12),
    "General Fusion": (0.08, 0.16),
    "Helion": (0.08, 0.20),
    "TAE": (0.08, 0.13),
    "Zap Energy": (0.08, 0.05),
}

for company in company_order:
    g = df[df["company"] == company].sort_values("statement_year")
    if g.empty:
        continue

    color = company_colors[company]
    ax.plot(g["statement_year"], g["years_away"], color=color, linestyle="-", linewidth=3.0, alpha=0.94, zorder=2)

    for _, row in g.iterrows():
        ax.scatter(
            row["statement_year"],
            row["years_away"],
            marker=markers[row["breakeven_definition"]],
            s=145,
            facecolor=color,
            edgecolor="black",
            linewidth=1.05,
            zorder=3,
        )

    last = g.iloc[-1]
    dx, dy = label_offsets.get(company, (0.08, 0.1))
    ax.annotate(
        company,
        (last["statement_year"], last["years_away"]),
        xytext=(last["statement_year"] + dx, last["years_away"] + dy),
        fontsize=11,
        fontweight="bold",
        va="center",
        ha="left",
        color=color,
        zorder=4,
        bbox=dict(facecolor="white", edgecolor="none", alpha=0.82, pad=1.0),
    )

legend_handles = [
    plt.Line2D([0], [0], marker=m, color="w", label=label, markerfacecolor="white", markeredgecolor="black", markersize=9.5)
    for _, label, m in marker_order
]
legend_handles.extend([
    plt.Line2D([0], [0], linestyle="-", color="#777777", linewidth=0.9, alpha=0.45, label="Diagonal = fixed target year"),
    plt.Line2D([0], [0], linestyle="--", color="#777777", linewidth=0.9, alpha=0.45, label="Horizontal = years away"),
])
ax.legend(
    handles=legend_handles,
    loc="lower left",
    frameon=True,
    fontsize=9.2,
    title="Breakeven definition",
    title_fontsize=10.2,
)

ax.text(
    2026.95,
    -0.33,
    "diagonal labels = target year",
    fontsize=8.8,
    alpha=0.68,
    ha="right",
    va="bottom",
    bbox=dict(facecolor="white", edgecolor="none", alpha=0.78, pad=1.1),
)

fig.text(
    0.5,
    0.982,
    "Fusion breakeven promises: do they actually get closer?",
    ha="center",
    va="top",
    fontsize=19,
    fontweight="bold",
)
fig.text(
    0.5,
    0.946,
    "Y-axis shows how far away each company’s promised breakeven target was when it made the claim",
    ha="center",
    va="top",
    fontsize=12,
)

ax.set_xlabel("Date of public statement", fontsize=11.5)
ax.set_ylabel("How many years away was breakeven?", fontsize=11.5)
ax.set_xlim(x_min, x_max)
ax.set_ylim(y_min, y_max)
ax.set_xticks(range(2019, 2028))
ax.set_yticks([0, 1, 2, 3, 4, 5])
ax.tick_params(axis="both", labelsize=10)

caption = (
    "Only companies with ≥2 public target statements across multiple years; lowest target retained per company/year. "
    "First-plasma claims excluded. ITER omitted: fusion-operations target has held at 2035. "
    "Short ticks on the zero-years-away line mark where fixed-target diagonals align with calendar years. "
    "Sources: company releases, IEEE Spectrum, Reuters, GeekWire, TechCrunch, Forbes."
)
fig.text(0.02, 0.018, textwrap.fill(caption, width=150), fontsize=8.5)

fig.subplots_adjust(left=0.075, right=0.985, bottom=0.135, top=0.915)

for ext in ["png", "pdf", "svg"]:
    kwargs = {"dpi": 260} if ext == "png" else {}
    fig.savefig(FIGURES / f"fusion_breakeven_drift_4x3.{ext}", **kwargs)
