"""
app.py — Global Crime Statistics Dashboard
Course: Exploratory Data Analysis | Instructor: Ali Hassan Sherazi
"""

import streamlit as st
import pandas as pd
import numpy as np

from filters import load_all, apply_filters, get_kpis
from charts import (
    chart_pie, chart_histogram, chart_line, chart_bar,
    chart_scatter, chart_box, chart_heatmap, chart_area,
    chart_countplot, chart_violin,
)

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Global Crime Statistics Dashboard",
    page_icon="🔍",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
    /* Main background */
    .stApp { background-color: #0d1117; color: #e6edf3; }
    .stSidebar { background-color: #161b22; }
    .stSidebar * { color: #e6edf3 !important; }

    /* KPI Cards */
    .kpi-card {
        background: linear-gradient(135deg, #1f2937 0%, #1f4e79 100%);
        border: 1px solid #2e75b6;
        border-radius: 10px;
        padding: 16px 20px;
        text-align: center;
        margin: 4px 0;
    }
    .kpi-label { font-size: 12px; color: #9dc3e6; text-transform: uppercase; letter-spacing: 0.5px; }
    .kpi-value { font-size: 22px; font-weight: 700; color: #f4b942; margin-top: 4px; }
    .kpi-sub   { font-size: 11px; color: #9dc3e6; margin-top: 2px; }

    /* Section headers */
    .section-header {
        font-size: 16px; font-weight: 700; color: #5ba4cf;
        border-left: 4px solid #2e75b6; padding-left: 10px;
        margin: 20px 0 10px 0;
    }

    /* Selectbox, slider labels */
    label { color: #e6edf3 !important; }

    /* Divider */
    hr { border-color: #21262d; }

    /* Plotly chart border */
    .stPlotlyChart { border-radius: 8px; overflow: hidden; }
</style>
""", unsafe_allow_html=True)


# ── Load data (cached) ────────────────────────────────────────────────────────
@st.cache_data(show_spinner="Loading datasets...")
def get_data():
    return load_all()

datasets = get_data()


# ══════════════════════════════════════════════════════════════════════════════
# SIDEBAR FILTERS
# ══════════════════════════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("## 🔍 Dashboard Filters")
    st.markdown("---")

    # Dataset selector
    dataset_name = st.selectbox(
        "📂 Select Dataset",
        list(datasets.keys()),
        help="Switch between the three UNODC crime datasets",
    )
    df_raw = datasets[dataset_name]

    st.markdown("---")

    # Year range slider
    yr_min, yr_max = int(df_raw["Year"].min()), int(df_raw["Year"].max())
    year_range = st.slider(
        "📅 Year Range",
        min_value=yr_min, max_value=yr_max,
        value=(yr_min, yr_max), step=1,
    )

    # Region multi-select
    all_regions = sorted(df_raw["Region"].unique().tolist())
    regions = st.multiselect(
        "🌍 Regions",
        options=all_regions,
        default=all_regions,
    )

    # Category multi-select
    all_cats = sorted(df_raw["Category"].unique().tolist())
    categories = st.multiselect(
        "📋 Crime Categories",
        options=all_cats,
        default=all_cats[:5] if len(all_cats) > 5 else all_cats,
    )

    # Unit filter
    unit = st.selectbox(
        "📏 Unit of Measurement",
        options=["All", "Counts", "Rate per 100,000 population"],
    )

    # Numerical range slider
    val_min = float(df_raw["VALUE"].min())
    val_max = float(df_raw["VALUE"].quantile(0.99))  # cap at 99th pct for usability
    value_range = st.slider(
        "🔢 Value Range",
        min_value=val_min, max_value=val_max,
        value=(val_min, val_max),
        format="%.0f",
    )

    # Text search
    search_text = st.text_input(
        "🔎 Search (Country / Category / Indicator)",
        placeholder="e.g. Germany, Homicide, Robbery …",
    )

    st.markdown("---")

    # Reset filters button
    if st.button("🔄 Reset All Filters", use_container_width=True):
        st.rerun()

    st.markdown("---")
    st.caption("📊 Data Source: UNODC Crime Trend Survey")
    st.caption("🧑‍🎓 EDA Project | Ali Hassan Sherazi")


# ══════════════════════════════════════════════════════════════════════════════
# APPLY FILTERS
# ══════════════════════════════════════════════════════════════════════════════
df = apply_filters(
    df_raw,
    year_range=year_range,
    regions=regions if regions else all_regions,
    categories=categories if categories else all_cats,
    unit=unit if unit != "All" else None,
    search_text=search_text if search_text else None,
    value_range=value_range,
)


# ══════════════════════════════════════════════════════════════════════════════
# HEADER
# ══════════════════════════════════════════════════════════════════════════════
st.markdown(
    "<h1 style='color:#5ba4cf; font-size:2rem; margin-bottom:0;'>🌐 Global Crime Statistics Dashboard</h1>",
    unsafe_allow_html=True
)
st.markdown(
    f"<p style='color:#9dc3e6; margin-top:4px;'>Analyzing <b>{dataset_name}</b> | "
    f"{year_range[0]}–{year_range[1]} | "
    f"{len(regions) if regions else len(all_regions)} region(s) selected | "
    f"<b>{len(df):,}</b> filtered records</p>",
    unsafe_allow_html=True
)
st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# KPI CARDS
# ══════════════════════════════════════════════════════════════════════════════
kpis = get_kpis(df)

k1, k2, k3, k4, k5 = st.columns(5)

def kpi_card(col, label, value, sub=""):
    col.markdown(
        f"""<div class="kpi-card">
            <div class="kpi-label">{label}</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-sub">{sub}</div>
        </div>""",
        unsafe_allow_html=True
    )

kpi_card(k1, "Total Records", f"{kpis['total_records']:,}")
kpi_card(k2, "Countries", f"{kpis['total_countries']}")
kpi_card(k3, "Year Span", kpis["year_span"])
kpi_card(k4, "Total Count", f"{kpis['total_value']:,.0f}", "Counts unit")
kpi_card(k5, "Highest", kpis["max_country"], f"{kpis['max_value']:,.0f}")

st.markdown("<br>", unsafe_allow_html=True)

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 1: DISTRIBUTION & PROPORTIONS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-header">📊 Distribution & Proportions</div>', unsafe_allow_html=True)
c1, c2 = st.columns(2)
with c1:
    st.pyplot(chart_pie(df, f"{dataset_name} — Regional Share"))
with c2:
    st.pyplot(chart_countplot(df, "Record Count by Region"))

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 2: TRENDS OVER TIME
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-header">📈 Trends Over Time</div>', unsafe_allow_html=True)
st.pyplot(chart_line(df, f"{dataset_name} — Trends by Region"))
st.pyplot(chart_area(df, f"{dataset_name} — Stacked Area (Cumulative)"))

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 3: COMPARATIVE ANALYSIS
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-header">🔢 Comparative Analysis</div>', unsafe_allow_html=True)
c3, c4 = st.columns(2)
with c3:
    st.pyplot(chart_bar(df, "Top 15 Countries by Total Count"))
with c4:
    st.pyplot(chart_scatter(df, "Year vs Total Count by Region"))

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# SECTION 4: STATISTICAL DISTRIBUTION
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-header">📉 Statistical Distribution</div>', unsafe_allow_html=True)
c5, c6 = st.columns(2)
with c5:
    st.pyplot(chart_histogram(df))
with c6:
    st.pyplot(chart_box(df))

c7, c8 = st.columns(2)
with c7:
    st.pyplot(chart_violin(df))
with c8:
    st.pyplot(chart_heatmap(df))

st.markdown("---")

# ══════════════════════════════════════════════════════════════════════════════
# DATA TABLE (filtered preview)
# ══════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-header">📋 Filtered Data Preview</div>', unsafe_allow_html=True)
st.dataframe(
    df.head(500).reset_index(drop=True),
    use_container_width=True,
    height=300,
)
st.caption(f"Showing first 500 of {len(df):,} filtered records.")

st.markdown("---")
st.markdown(
    "<center><small style='color:#555'>Global Crime Statistics Dashboard · "
    "UNODC Data · EDA Course Project</small></center>",
    unsafe_allow_html=True
)
