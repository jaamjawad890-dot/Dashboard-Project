"""
charts.py — All required chart/visualization functions
Charts: Pie, Histogram, Line, Bar, Scatter, Box, Heatmap, Area, Count, Violin
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns

# ── Global style ─────────────────────────────────────────────────────────────
PALETTE = [
    "#1f4e79", "#2e75b6", "#5ba4cf", "#9dc3e6",
    "#c55a11", "#f4b942", "#70ad47", "#a9d18e",
    "#7030a0", "#c45bbd",
]
BG      = "#0d1117"
FG      = "#e6edf3"
GRID    = "#21262d"
ACCENT  = "#2e75b6"

def _style(fig, ax_or_axes):
    """Apply dark theme to figure and axes."""
    fig.patch.set_facecolor(BG)
    axes = ax_or_axes if hasattr(ax_or_axes, "__iter__") else [ax_or_axes]
    for ax in axes:
        ax.set_facecolor(BG)
        ax.tick_params(colors=FG, labelsize=9)
        ax.xaxis.label.set_color(FG)
        ax.yaxis.label.set_color(FG)
        ax.title.set_color(FG)
        for spine in ax.spines.values():
            spine.set_edgecolor(GRID)
        ax.grid(color=GRID, linewidth=0.6, linestyle="--", alpha=0.6)


def _fig(w=9, h=5):
    return plt.subplots(figsize=(w, h))


# ── 1. PIE CHART ─────────────────────────────────────────────────────────────
def chart_pie(df: pd.DataFrame, title: str = "Crime Distribution by Region") -> plt.Figure:
    data = (
        df[df["Unit of measurement"] == "Counts"]
        .groupby("Region")["VALUE"].sum()
        .nlargest(8)
    )
    if data.empty:
        data = df.groupby("Region")["VALUE"].sum().nlargest(8)

    fig, ax = _fig(8, 6)
    wedges, texts, autotexts = ax.pie(
        data.values,
        labels=data.index,
        autopct="%1.1f%%",
        colors=PALETTE[:len(data)],
        startangle=140,
        wedgeprops=dict(edgecolor=BG, linewidth=1.5),
    )
    for t in texts:
        t.set_color(FG)
        t.set_fontsize(9)
    for at in autotexts:
        at.set_color(FG)
        at.set_fontsize(8)
    ax.set_title(title, color=FG, fontsize=13, fontweight="bold", pad=12)
    _style(fig, ax)
    ax.grid(False)
    fig.tight_layout()
    return fig


# ── 2. HISTOGRAM ─────────────────────────────────────────────────────────────
def chart_histogram(df: pd.DataFrame, title: str = "Distribution of Crime Values") -> plt.Figure:
    data = df[df["Unit of measurement"] == "Counts"]["VALUE"].dropna()
    data = data[data > 0]
    fig, ax = _fig()
    ax.hist(
        np.log1p(data), bins=40,
        color=ACCENT, edgecolor=BG, alpha=0.85,
    )
    ax.set_xlabel("Log(Value + 1)", color=FG)
    ax.set_ylabel("Frequency", color=FG)
    ax.set_title(title, color=FG, fontsize=13, fontweight="bold")
    _style(fig, ax)
    fig.tight_layout()
    return fig


# ── 3. LINE CHART ─────────────────────────────────────────────────────────────
def chart_line(df: pd.DataFrame, title: str = "Crime Trends Over Time by Region") -> plt.Figure:
    data = (
        df[df["Unit of measurement"] == "Counts"]
        .groupby(["Year", "Region"])["VALUE"].sum()
        .reset_index()
    )
    fig, ax = _fig(10, 5)
    for i, region in enumerate(data["Region"].unique()):
        sub = data[data["Region"] == region].sort_values("Year")
        ax.plot(sub["Year"], sub["VALUE"], marker="o", markersize=3,
                linewidth=2, label=region, color=PALETTE[i % len(PALETTE)])
    ax.set_xlabel("Year", color=FG)
    ax.set_ylabel("Total Count", color=FG)
    ax.set_title(title, color=FG, fontsize=13, fontweight="bold")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
    leg = ax.legend(fontsize=8, framealpha=0.2, labelcolor=FG, facecolor=BG)
    _style(fig, ax)
    fig.tight_layout()
    return fig


# ── 4. BAR CHART ─────────────────────────────────────────────────────────────
def chart_bar(df: pd.DataFrame, title: str = "Top 15 Countries by Crime Count") -> plt.Figure:
    data = (
        df[df["Unit of measurement"] == "Counts"]
        .groupby("Country")["VALUE"].sum()
        .nlargest(15)
        .sort_values()
    )
    fig, ax = _fig(9, 6)
    bars = ax.barh(data.index, data.values,
                   color=PALETTE[:len(data)], edgecolor=BG, height=0.7)
    ax.set_xlabel("Total Count", color=FG)
    ax.set_title(title, color=FG, fontsize=13, fontweight="bold")
    ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
    _style(fig, ax)
    fig.tight_layout()
    return fig


# ── 5. SCATTER PLOT ──────────────────────────────────────────────────────────
def chart_scatter(df: pd.DataFrame, title: str = "Crime Value vs Year by Region") -> plt.Figure:
    data = (
        df[df["Unit of measurement"] == "Counts"]
        .groupby(["Year", "Region"])["VALUE"].sum()
        .reset_index()
    )
    fig, ax = _fig()
    regions = data["Region"].unique()
    for i, r in enumerate(regions):
        sub = data[data["Region"] == r]
        ax.scatter(sub["Year"], sub["VALUE"], label=r,
                   color=PALETTE[i % len(PALETTE)], alpha=0.75, s=40)
    ax.set_xlabel("Year", color=FG)
    ax.set_ylabel("Total Count", color=FG)
    ax.set_title(title, color=FG, fontsize=13, fontweight="bold")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
    leg = ax.legend(fontsize=8, framealpha=0.2, labelcolor=FG, facecolor=BG)
    _style(fig, ax)
    fig.tight_layout()
    return fig


# ── 6. BOX PLOT ──────────────────────────────────────────────────────────────
def chart_box(df: pd.DataFrame, title: str = "Crime Value Distribution by Region") -> plt.Figure:
    data = df[df["Unit of measurement"] == "Counts"][["Region", "VALUE"]].dropna()
    data = data[data["VALUE"] > 0]
    fig, ax = _fig(9, 5)
    regions = sorted(data["Region"].unique())
    bp_data = [np.log1p(data[data["Region"] == r]["VALUE"].values) for r in regions]
    bp = ax.boxplot(bp_data, labels=regions, patch_artist=True, notch=False,
                    medianprops=dict(color="#f4b942", linewidth=2))
    for patch, color in zip(bp["boxes"], PALETTE):
        patch.set_facecolor(color)
        patch.set_alpha(0.8)
    ax.set_xlabel("Region", color=FG)
    ax.set_ylabel("Log(Value + 1)", color=FG)
    ax.set_title(title, color=FG, fontsize=13, fontweight="bold")
    plt.xticks(rotation=20, ha="right")
    _style(fig, ax)
    fig.tight_layout()
    return fig


# ── 7. HEATMAP ───────────────────────────────────────────────────────────────
def chart_heatmap(df: pd.DataFrame, title: str = "Crime Correlation Heatmap (Region × Year Decade)") -> plt.Figure:
    data = df[df["Unit of measurement"] == "Counts"].copy()
    data["Decade"] = (data["Year"] // 10 * 10).astype(str) + "s"
    pivot = (
        data.groupby(["Region", "Decade"])["VALUE"]
        .sum()
        .unstack(fill_value=0)
    )
    fig, ax = _fig(9, 5)
    sns.heatmap(
        pivot, ax=ax, cmap="YlOrRd", fmt=".0f",
        linewidths=0.4, linecolor=BG,
        annot=True, annot_kws={"size": 7},
        cbar_kws={"shrink": 0.8},
    )
    ax.set_title(title, color=FG, fontsize=13, fontweight="bold", pad=10)
    ax.set_xlabel("Decade", color=FG)
    ax.set_ylabel("Region", color=FG)
    ax.tick_params(colors=FG, labelsize=8)
    cbar = ax.collections[0].colorbar
    cbar.ax.tick_params(colors=FG, labelsize=7)
    cbar.ax.yaxis.label.set_color(FG)
    fig.patch.set_facecolor(BG)
    ax.set_facecolor(BG)
    fig.tight_layout()
    return fig


# ── 8. AREA CHART ────────────────────────────────────────────────────────────
def chart_area(df: pd.DataFrame, title: str = "Cumulative Crime Trends Over Time") -> plt.Figure:
    data = (
        df[df["Unit of measurement"] == "Counts"]
        .groupby(["Year", "Region"])["VALUE"].sum()
        .unstack(fill_value=0)
        .sort_index()
    )
    fig, ax = _fig(10, 5)
    ax.stackplot(data.index, data.T.values,
                 labels=data.columns,
                 colors=PALETTE[:len(data.columns)],
                 alpha=0.8)
    ax.set_xlabel("Year", color=FG)
    ax.set_ylabel("Total Count", color=FG)
    ax.set_title(title, color=FG, fontsize=13, fontweight="bold")
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x:,.0f}"))
    leg = ax.legend(fontsize=8, loc="upper left", framealpha=0.2,
                    labelcolor=FG, facecolor=BG)
    _style(fig, ax)
    fig.tight_layout()
    return fig


# ── 9. COUNT PLOT ─────────────────────────────────────────────────────────────
def chart_countplot(df: pd.DataFrame, title: str = "Number of Records by Region") -> plt.Figure:
    data = df["Region"].value_counts()
    fig, ax = _fig(8, 5)
    bars = ax.bar(data.index, data.values,
                  color=PALETTE[:len(data)], edgecolor=BG, width=0.6)
    ax.set_xlabel("Region", color=FG)
    ax.set_ylabel("Record Count", color=FG)
    ax.set_title(title, color=FG, fontsize=13, fontweight="bold")
    plt.xticks(rotation=15, ha="right")
    _style(fig, ax)
    fig.tight_layout()
    return fig


# ── 10. VIOLIN PLOT ──────────────────────────────────────────────────────────
def chart_violin(df: pd.DataFrame, title: str = "Crime Value Density by Region") -> plt.Figure:
    data = df[df["Unit of measurement"] == "Counts"][["Region", "VALUE"]].dropna()
    data = data[data["VALUE"] > 0].copy()
    data["log_value"] = np.log1p(data["VALUE"])
    fig, ax = _fig(9, 5)
    regions = sorted(data["Region"].unique())
    parts = ax.violinplot(
        [data[data["Region"] == r]["log_value"].values for r in regions],
        positions=range(len(regions)),
        showmedians=True, showmeans=False,
    )
    for i, pc in enumerate(parts["bodies"]):
        pc.set_facecolor(PALETTE[i % len(PALETTE)])
        pc.set_alpha(0.8)
    parts["cmedians"].set_color("#f4b942")
    parts["cmaxes"].set_color(FG)
    parts["cmins"].set_color(FG)
    parts["cbars"].set_color(FG)
    ax.set_xticks(range(len(regions)))
    ax.set_xticklabels(regions, rotation=15, ha="right")
    ax.set_xlabel("Region", color=FG)
    ax.set_ylabel("Log(Value + 1)", color=FG)
    ax.set_title(title, color=FG, fontsize=13, fontweight="bold")
    _style(fig, ax)
    fig.tight_layout()
    return fig
