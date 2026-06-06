"""
filters.py — Data loading, cleaning, and filtering functions
"""

import pandas as pd
import numpy as np
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "data")

HOMICIDE_FILE    = os.path.join(DATA_DIR, "data_cts_intentional_homicide.xlsx")
CORRUPTION_FILE  = os.path.join(DATA_DIR, "data_cts_corruption_and_economic_crime.xlsx")
VIOLENT_FILE     = os.path.join(DATA_DIR, "data_cts_violent_and_sexual_crime.xlsx")


def _load_sheet(filepath: str, sheet_name: str) -> pd.DataFrame:
    """Load a UNODC-formatted sheet (header on row 2) and clean it."""
    df = pd.read_excel(filepath, sheet_name=sheet_name, header=2)
    df = df.dropna(how="all")
    df.columns = df.columns.str.strip()
    # Cast Year to int where possible
    df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
    df["VALUE"] = pd.to_numeric(df["VALUE"], errors="coerce")
    df = df.dropna(subset=["Year", "VALUE"])
    df["Year"] = df["Year"].astype(int)
    # Fill string columns
    for col in ["Country", "Region", "Subregion", "Indicator",
                "Dimension", "Category", "Sex", "Age",
                "Unit of measurement", "Source"]:
        if col in df.columns:
            df[col] = df[col].fillna("Unknown").astype(str).str.strip()
    return df


@pd.api.extensions.register_dataframe_accessor("crime")
class _Dummy:
    pass


# ── Public loaders ──────────────────────────────────────────────────────────

def load_homicide() -> pd.DataFrame:
    return _load_sheet(HOMICIDE_FILE, "data_cts_intentional_homicide")


def load_corruption() -> pd.DataFrame:
    return _load_sheet(CORRUPTION_FILE, "data_cts_corruption_and_economi")


def load_violent() -> pd.DataFrame:
    return _load_sheet(VIOLENT_FILE, "data_cts_violent_and_sexual_cri")


def load_all() -> dict[str, pd.DataFrame]:
    """Return dict with all three datasets."""
    return {
        "Homicide": load_homicide(),
        "Corruption & Economic Crime": load_corruption(),
        "Violent & Sexual Crime": load_violent(),
    }


# ── Filter helpers ───────────────────────────────────────────────────────────

def apply_filters(
    df: pd.DataFrame,
    year_range: tuple[int, int] | None = None,
    regions: list[str] | None = None,
    categories: list[str] | None = None,
    unit: str | None = None,
    search_text: str | None = None,
    value_range: tuple[float, float] | None = None,
) -> pd.DataFrame:
    """Apply all sidebar filters to a dataframe and return filtered copy."""
    filtered = df.copy()

    if year_range:
        filtered = filtered[
            (filtered["Year"] >= year_range[0]) &
            (filtered["Year"] <= year_range[1])
        ]

    if regions and len(regions) > 0:
        filtered = filtered[filtered["Region"].isin(regions)]

    if categories and len(categories) > 0:
        filtered = filtered[filtered["Category"].isin(categories)]

    if unit and unit != "All":
        filtered = filtered[filtered["Unit of measurement"] == unit]

    if search_text and search_text.strip():
        mask = (
            filtered["Country"].str.contains(search_text, case=False, na=False) |
            filtered["Category"].str.contains(search_text, case=False, na=False) |
            filtered["Indicator"].str.contains(search_text, case=False, na=False)
        )
        filtered = filtered[mask]

    if value_range:
        filtered = filtered[
            (filtered["VALUE"] >= value_range[0]) &
            (filtered["VALUE"] <= value_range[1])
        ]

    return filtered


def get_kpis(df: pd.DataFrame) -> dict:
    """Compute KPI summary stats from a filtered dataframe."""
    counts_df = df[df["Unit of measurement"] == "Counts"]
    return {
        "total_records": len(df),
        "total_countries": df["Country"].nunique(),
        "year_span": f"{df['Year'].min()} – {df['Year'].max()}" if len(df) else "—",
        "total_value": counts_df["VALUE"].sum(),
        "avg_value": counts_df["VALUE"].mean(),
        "max_value": counts_df["VALUE"].max(),
        "max_country": counts_df.loc[counts_df["VALUE"].idxmax(), "Country"] if len(counts_df) else "—",
    }
