"""
AGNI — Automated Generalized Nexus for Intelligence
A Streamlit application for dataset ingestion, data quality, cleaning and EDA.

Run:
    streamlit run app.py

Expected packages:
    streamlit pandas numpy matplotlib seaborn openpyxl
"""

from __future__ import annotations

from io import BytesIO
from typing import Dict, List, Tuple
import re
import hashlib

import numpy as np
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt
import seaborn as sns


# ---------------------------------------------------------------------
# Page setup and styling
# ---------------------------------------------------------------------

st.set_page_config(
    page_title="AGNI | Data Intelligence Platform",
    page_icon="🔥",
    layout="wide",
    initial_sidebar_state="expanded",
)

sns.set_theme(
    style="darkgrid",
    rc={
        "figure.facecolor": "#0b1220",
        "axes.facecolor": "#111c2d",
        "axes.edgecolor": "#26364d",
        "axes.labelcolor": "#cbd5e1",
        "text.color": "#e8eef7",
        "xtick.color": "#a9b8cc",
        "ytick.color": "#a9b8cc",
        "grid.color": "#26364d",
        "grid.alpha": 0.55,
        "axes.titleweight": "bold",
        "axes.titlecolor": "#f3f7fc",
        "font.family": "DejaVu Sans",
    },
)

st.markdown(
    """
    <style>
    /* ================================================================
       AGNI visual layer — styling only; data and workflow logic unchanged
       ================================================================ */
    :root {
        --agni-bg: #090d16;
        --agni-panel: #111827;
        --agni-panel-2: #151f30;
        --agni-line: rgba(148, 163, 184, .16);
        --agni-text: #edf3fb;
        --agni-muted: #94a3b8;
        --agni-cyan: #38d6d0;
        --agni-blue: #60a5fa;
        --agni-orange: #ff8a3d;
    }

    html, body, [data-testid="stAppViewContainer"] {
        background: radial-gradient(ellipse at 12% 0%, #17243a 0%, var(--agni-bg) 43%, #080b12 100%);
        color: var(--agni-text);
    }
    [data-testid="stHeader"] { background: rgba(9, 13, 22, .72); }
    [data-testid="stToolbar"] { right: 1.5rem; }
    .block-container {
        max-width: 1500px;
        padding-top: 2rem;
        padding-bottom: 4rem;
    }

    /* Brand hero */
    .agni-hero {
        position: relative;
        overflow: hidden;
        padding: 1.65rem 1.9rem 1.55rem;
        margin: .1rem 0 1.7rem;
        border: 1px solid rgba(56, 214, 208, .25);
        border-radius: 22px;
        background: linear-gradient(115deg, rgba(19, 37, 57, .97), rgba(16, 25, 40, .94) 55%, rgba(44, 28, 27, .9));
        box-shadow: 0 18px 55px rgba(0, 0, 0, .24), inset 0 1px 0 rgba(255,255,255,.05);
    }
    .agni-hero:after {
        content: "";
        position: absolute;
        width: 250px; height: 250px;
        right: -65px; top: -130px;
        border-radius: 50%;
        background: radial-gradient(circle, rgba(255,138,61,.22), transparent 68%);
        pointer-events: none;
    }
    .agni-eyebrow {
        color: var(--agni-cyan); font-size: .72rem; font-weight: 800;
        letter-spacing: .2em; text-transform: uppercase; margin-bottom: .45rem;
    }
    .agni-brand {
        color: #fff; font-size: clamp(2.15rem, 4vw, 3.2rem);
        line-height: 1.05; font-weight: 850; letter-spacing: -.045em;
        margin: 0;
    }
    .agni-subtitle { color: #b7c6d9; font-size: 1rem; margin-top: .65rem; }
    .agni-tag {
        display: inline-block; margin-top: 1rem; padding: .38rem .75rem;
        color: #d9fffc; background: rgba(56,214,208,.1);
        border: 1px solid rgba(56,214,208,.23); border-radius: 999px;
        font-size: .75rem; font-weight: 650;
    }

    /* Section hierarchy */
    h1, h2, h3 { color: #f4f7fc !important; letter-spacing: -.025em; }
    h2 {
        padding: .15rem 0 .7rem;
        margin-top: 1.4rem !important;
        border-bottom: 1px solid var(--agni-line);
        font-size: 1.45rem !important;
    }
    h3 { font-size: 1.08rem !important; margin-top: 1.2rem !important; }
    p, li, label, .stMarkdown { color: #d4deeb; }
    [data-testid="stCaptionContainer"] { color: var(--agni-muted); }
    hr { border-color: var(--agni-line) !important; }

    /* Sidebar workspace */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #101a2a 0%, #0b111d 100%);
        border-right: 1px solid var(--agni-line);
    }
    [data-testid="stSidebar"] [data-testid="stHeader"] { background: transparent; }
    [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 { border: 0; }
    [data-testid="stSidebar"] [data-testid="stFileUploader"] {
        padding: .65rem; border: 1px dashed rgba(56,214,208,.42);
        border-radius: 14px; background: rgba(56,214,208,.045);
    }

    /* KPI cards */
    [data-testid="stMetric"] {
        min-height: 116px;
        padding: 1rem 1.1rem;
        border: 1px solid rgba(148,163,184,.18);
        border-radius: 16px;
        background: linear-gradient(145deg, rgba(25,39,59,.96), rgba(16,25,39,.96));
        box-shadow: 0 8px 24px rgba(0,0,0,.16);
        transition: transform .18s ease, border-color .18s ease;
    }
    [data-testid="stMetric"]:hover { transform: translateY(-2px); border-color: rgba(56,214,208,.48); }
    [data-testid="stMetricLabel"] p { color: #9fb0c5 !important; font-size: .8rem !important; font-weight: 650; }
    [data-testid="stMetricValue"] { color: #f8fbff !important; font-size: 1.75rem !important; font-weight: 800; }
    [data-testid="stMetricDelta"] { font-size: .78rem; }

    /* Dataframes and charts */
    [data-testid="stDataFrame"], [data-testid="stTable"] {
        border: 1px solid var(--agni-line); border-radius: 13px; overflow: hidden;
        background: rgba(17,24,39,.72);
    }
    [data-testid="stImage"] img { border-radius: 14px; }
    [data-testid="stPlotlyChart"], [data-testid="stPyplotGlobalUse"] {
        border: 1px solid var(--agni-line); border-radius: 15px;
        padding: .35rem; background: rgba(17,24,39,.55);
    }

    /* Inputs, buttons, expanders */
    [data-testid="stSelectbox"] > div > div,
    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input,
    [data-testid="stMultiSelect"] > div > div {
        background: #121d2c; border-color: rgba(148,163,184,.24); border-radius: 10px;
    }
    [data-testid="stCheckbox"] label { color: #dbe5f1; }
    .stButton > button, .stDownloadButton > button, [data-testid="stFormSubmitButton"] button {
        border: 1px solid rgba(56,214,208,.38);
        border-radius: 10px;
        color: #eaffff;
        background: linear-gradient(110deg, #087f83, #1769a5);
        font-weight: 700;
        transition: all .18s ease;
    }
    .stButton > button:hover, .stDownloadButton > button:hover,
    [data-testid="stFormSubmitButton"] button:hover {
        border-color: var(--agni-cyan); color: #fff;
        box-shadow: 0 0 0 3px rgba(56,214,208,.12);
        transform: translateY(-1px);
    }
    [data-testid="stExpander"] {
        border: 1px solid var(--agni-line); border-radius: 13px;
        background: rgba(17,24,39,.58); overflow: hidden;
    }
    [data-testid="stAlert"] { border-radius: 12px; border: 1px solid var(--agni-line); }
    [data-testid="stForm"] {
        padding: 1.15rem; border: 1px solid var(--agni-line);
        border-radius: 16px; background: rgba(17,24,39,.62);
    }

    /* Mobile layout */
    @media (max-width: 768px) {
        .block-container { padding: 1rem .8rem 2rem; }
        .agni-hero { padding: 1.25rem; border-radius: 16px; }
        [data-testid="stMetric"] { min-height: 96px; }
    }


    /* ================================================================
       AGNI visual refinement — layout polish, hierarchy and interaction
       ================================================================ */
    :root {
        --agni-bg: #080e19;
        --agni-panel: #101b2b;
        --agni-panel-raised: #142238;
        --agni-line: rgba(148, 170, 198, .17);
        --agni-cyan: #48e0d2;
        --agni-blue: #72a9ff;
        --agni-orange: #ff9a55;
    }

    * { scrollbar-color: #34465f #0b1320; scrollbar-width: thin; }
    body, [data-testid="stAppViewContainer"] {
        font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
        letter-spacing: .005em;
    }
    [data-testid="stAppViewContainer"] {
        background:
          radial-gradient(ellipse at 78% 3%, rgba(34, 91, 117, .16), transparent 28%),
          radial-gradient(ellipse at 4% 35%, rgba(27, 57, 100, .15), transparent 32%),
          linear-gradient(145deg, #0a1220 0%, #080d17 58%, #090f1b 100%);
    }
    .block-container {
        max-width: 1580px;
        padding-left: clamp(1rem, 3vw, 3rem);
        padding-right: clamp(1rem, 3vw, 3rem);
    }

    /* Brand panel: richer lighting and a restrained accent rail. */
    .agni-hero {
        min-height: 205px;
        display: flex;
        flex-direction: column;
        justify-content: center;
        border-radius: 24px;
        border-color: rgba(72, 224, 210, .30);
        background:
          radial-gradient(circle at 92% 18%, rgba(255, 145, 77, .18), transparent 20%),
          radial-gradient(circle at 72% 115%, rgba(63, 151, 221, .17), transparent 34%),
          linear-gradient(112deg, #14263b 0%, #101b2c 56%, #211c25 100%);
        box-shadow: 0 22px 65px rgba(0,0,0,.28), inset 0 1px 0 rgba(255,255,255,.055);
    }
    .agni-hero:before {
        content: "";
        position: absolute;
        left: 0; top: 18%; bottom: 18%; width: 3px;
        border-radius: 0 5px 5px 0;
        background: linear-gradient(180deg, var(--agni-cyan), var(--agni-blue), var(--agni-orange));
        box-shadow: 0 0 22px rgba(72,224,210,.4);
    }
    .agni-brand { text-shadow: 0 5px 28px rgba(0,0,0,.28); }
    .agni-tag { backdrop-filter: blur(10px); }

    /* More deliberate section hierarchy. */
    h1, h2, h3 { text-wrap: balance; }
    h2 {
        position: relative;
        display: flex;
        align-items: center;
        gap: .65rem;
        padding: .35rem 0 .85rem;
        margin-top: 2.15rem !important;
        border-bottom: 1px solid rgba(120, 153, 190, .16);
        font-size: clamp(1.25rem, 1.8vw, 1.55rem) !important;
        font-weight: 780 !important;
    }
    h2:after {
        content: "";
        position: absolute;
        left: 0; bottom: -1px;
        width: 72px; height: 2px;
        border-radius: 3px;
        background: linear-gradient(90deg, var(--agni-cyan), transparent);
    }
    h3 {
        margin-top: 1.55rem !important;
        color: #e9f2ff !important;
        font-weight: 720 !important;
    }
    p, li { line-height: 1.68; }
    [data-testid="stCaptionContainer"] { line-height: 1.55; }

    /* Sidebar workspace. */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #111d30 0%, #0c1422 60%, #0a111d 100%);
        border-right: 1px solid rgba(124, 158, 194, .17);
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] ol {
        padding-left: 1.35rem;
    }
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] li {
        padding: .25rem 0 .25rem .15rem;
        color: #c8d6e8;
    }
    [data-testid="stSidebar"] [data-testid="stFileUploader"] section {
        border-radius: 13px;
        background: rgba(72,224,210,.035);
    }
    [data-testid="stSidebar"] hr { margin: 1.4rem 0; }

    /* KPI cards: accent strip, deeper contrast, clearer number hierarchy. */
    [data-testid="stMetric"] {
        position: relative;
        overflow: hidden;
        min-height: 126px;
        padding: 1.05rem 1.15rem 1rem;
        border: 1px solid rgba(130, 160, 194, .19);
        border-radius: 17px;
        background: linear-gradient(145deg, rgba(24, 41, 63, .98), rgba(14, 24, 39, .98));
        box-shadow: 0 12px 28px rgba(0,0,0,.19), inset 0 1px 0 rgba(255,255,255,.035);
    }
    [data-testid="stMetric"]:before {
        content: "";
        position: absolute;
        left: 0; right: 0; top: 0; height: 2px;
        background: linear-gradient(90deg, var(--agni-cyan), rgba(114,169,255,.45), transparent 85%);
        opacity: .85;
    }
    [data-testid="stMetricLabel"] p {
        color: #a9bad0 !important;
        font-size: .78rem !important;
        font-weight: 700 !important;
        letter-spacing: .035em;
        text-transform: uppercase;
    }
    [data-testid="stMetricValue"] {
        color: #f4f8ff !important;
        font-size: clamp(1.45rem, 2vw, 1.9rem) !important;
        font-weight: 820 !important;
        letter-spacing: -.035em;
    }

    /* Tables: cleaner frame and more legible headers. */
    [data-testid="stDataFrame"], [data-testid="stTable"] {
        border: 1px solid rgba(130,160,194,.19);
        border-radius: 14px;
        overflow: hidden;
        background: rgba(13, 22, 36, .78);
        box-shadow: 0 8px 24px rgba(0,0,0,.12);
    }
    [data-testid="stDataFrame"] [role="columnheader"] {
        background: #17263a;
        color: #e6effb;
        font-weight: 700;
    }

    /* Charts sit on the same visual surface as the rest of the dashboard. */
    [data-testid="stPyplotGlobalUse"], [data-testid="stPlotlyChart"] {
        padding: .55rem;
        border: 1px solid rgba(130,160,194,.18);
        border-radius: 16px;
        background: linear-gradient(145deg, rgba(17,29,46,.92), rgba(12,20,33,.92));
        box-shadow: 0 10px 28px rgba(0,0,0,.14);
    }

    /* Inputs and controls. */
    [data-testid="stSelectbox"] > div > div,
    [data-testid="stMultiSelect"] > div > div,
    [data-testid="stTextInput"] input,
    [data-testid="stNumberInput"] input,
    [data-testid="stDateInput"] input {
        background: #111e30;
        border: 1px solid rgba(139,165,196,.24);
        border-radius: 11px;
    }
    [data-testid="stSelectbox"] > div > div:focus-within,
    [data-testid="stMultiSelect"] > div > div:focus-within,
    [data-testid="stTextInput"] input:focus,
    [data-testid="stNumberInput"] input:focus {
        border-color: rgba(72,224,210,.72);
        box-shadow: 0 0 0 3px rgba(72,224,210,.10);
    }
    .stButton > button, .stDownloadButton > button,
    [data-testid="stFormSubmitButton"] button {
        min-height: 2.55rem;
        border-radius: 11px;
        letter-spacing: .01em;
        box-shadow: 0 7px 18px rgba(0,0,0,.16);
    }
    [data-testid="stExpander"] {
        border: 1px solid rgba(130,160,194,.18);
        border-radius: 14px;
        background: rgba(15,25,40,.70);
        overflow: hidden;
    }
    [data-testid="stExpander"] summary {
        font-weight: 650;
    }
    [data-testid="stAlert"] {
        border-radius: 13px;
        backdrop-filter: blur(8px);
    }

    /* Less clutter on narrow screens. */
    @media (max-width: 900px) {
        .block-container { padding-top: 1.2rem; }
        .agni-hero { min-height: 175px; }
    }
    @media (max-width: 640px) {
        .block-container { padding: 1rem .75rem 2rem; }
        .agni-hero { min-height: 150px; padding: 1.1rem; }
        .agni-brand { font-size: 2.15rem; }
        [data-testid="stMetric"] { min-height: 100px; padding: .8rem; }
    }

    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <section class="agni-hero">
      <div class="agni-eyebrow">DATA INTELLIGENCE PLATFORM</div>
      <div class="agni-brand">🔥 AGNI</div>
      <div class="agni-subtitle">Automated Generalized Nexus for Intelligence</div>
      <div class="agni-tag">From Raw Data to Reliable Intelligence</div>
    </section>
    """,
    unsafe_allow_html=True,
)


# ---------------------------------------------------------------------
# General helpers
# ---------------------------------------------------------------------

ID_NAME_PATTERN = re.compile(
    r"(^id$|(^|_)(id|uuid|guid|identifier|key)(_|$)|"
    r"(order|customer|product|seller|review|payment|shipping)_id$)",
    re.IGNORECASE,
)

DATE_NAME_PATTERN = re.compile(
    r"(date|time|timestamp|_at$|_on$|datetime)",
    re.IGNORECASE,
)

NUMERIC_NAME_HINTS = (
    "price", "amount", "value", "cost", "fee", "freight", "payment",
    "quantity", "qty", "weight", "score", "rating", "age", "salary",
    "distance", "duration", "days", "hours", "minutes", "count",
    "total", "revenue", "profit", "discount", "percentage", "percent",
)


def is_identifier_name(column_name: str) -> bool:
    """Return True for columns that look like record identifiers."""
    name = str(column_name).strip().lower()
    if ID_NAME_PATTERN.search(name):
        return True
    # Common identifier names that do not necessarily end in "_id".
    if name in {"index", "unnamed: 0", "row_number", "serial_number"}:
        return True
    return False


def safe_to_datetime(series: pd.Series) -> Tuple[pd.Series, float]:
    """Parse a series as datetimes and return parsed values + success ratio."""
    try:
        parsed = pd.to_datetime(series, errors="coerce", format="mixed")
    except (TypeError, ValueError):
        parsed = pd.to_datetime(series, errors="coerce")
    ratio = float(parsed.notna().mean()) if len(series) else 0.0
    return parsed, ratio


def infer_schema(df: pd.DataFrame) -> Dict[str, List[str]]:
    """
    Infer useful analysis roles without treating identifiers as measurements.

    Numeric-looking text is converted for analysis when almost all non-null
    values are numeric. Date-looking columns are detected before numeric text.
    """
    roles = {
        "numeric": [],
        "categorical": [],
        "dates": [],
        "identifiers": [],
        "high_cardinality_text": [],
        "other": [],
    }

    row_count = max(len(df), 1)

    for col in df.columns:
        name = str(col)
        series = df[col]
        non_null = series.dropna()

        if is_identifier_name(name):
            roles["identifiers"].append(name)
            continue

        if pd.api.types.is_bool_dtype(series):
            roles["categorical"].append(name)
            continue

        # Native datetime columns.
        if pd.api.types.is_datetime64_any_dtype(series):
            roles["dates"].append(name)
            continue

        # Detect dates before trying numeric conversion.
        parsed_dates, date_ratio = safe_to_datetime(series) if (
            pd.api.types.is_object_dtype(series)
            or pd.api.types.is_string_dtype(series)
        ) else (None, 0.0)

        date_name_hint = bool(DATE_NAME_PATTERN.search(name))
        if parsed_dates is not None and (
            (date_name_hint and date_ratio >= 0.50) or date_ratio >= 0.90
        ):
            roles["dates"].append(name)
            continue

        # Native numeric columns.
        if pd.api.types.is_numeric_dtype(series):
            if series.nunique(dropna=True) <= 1:
                roles["other"].append(name)
            else:
                roles["numeric"].append(name)
            continue

        # Numeric-looking text. Avoid converting identifiers and codes.
        if len(non_null):
            converted = pd.to_numeric(non_null.astype(str).str.replace(",", "", regex=False),
                                      errors="coerce")
            numeric_ratio = float(converted.notna().mean())
            has_numeric_name_hint = any(hint in name.lower() for hint in NUMERIC_NAME_HINTS)
            if numeric_ratio >= 0.95 and (
                has_numeric_name_hint or converted.nunique(dropna=True) > 10
            ):
                roles["numeric"].append(name)
                continue

        # Low-cardinality text is categorical. High-cardinality free text
        # is not charted as a category because its chart is usually misleading.
        unique_count = int(series.nunique(dropna=True))
        category_limit = min(50, max(10, int(np.sqrt(row_count) * 2)))
        if unique_count == 0:
            roles["other"].append(name)
        elif unique_count <= category_limit:
            roles["categorical"].append(name)
        else:
            roles["high_cardinality_text"].append(name)

    return roles


def analysis_frame(df: pd.DataFrame, columns: List[str]) -> pd.DataFrame:
    """Return selected columns converted to numeric values for analysis."""
    if not columns:
        return pd.DataFrame(index=df.index)

    output = pd.DataFrame(index=df.index)
    for col in columns:
        if pd.api.types.is_numeric_dtype(df[col]):
            output[col] = pd.to_numeric(df[col], errors="coerce")
        else:
            output[col] = pd.to_numeric(
                df[col].astype(str).str.replace(",", "", regex=False),
                errors="coerce",
            )
    return output


def load_dataset(uploaded_file) -> pd.DataFrame:
    """Load CSV or Excel data with a helpful error if parsing fails."""
    file_bytes = uploaded_file.getvalue()
    file_name = uploaded_file.name.lower()

    if file_name.endswith(".csv"):
        # utf-8-sig handles common CSV files exported with a BOM.
        try:
            return pd.read_csv(BytesIO(file_bytes), encoding="utf-8-sig")
        except UnicodeDecodeError:
            return pd.read_csv(BytesIO(file_bytes), encoding="latin-1")

    if file_name.endswith((".xlsx", ".xls")):
        return pd.read_excel(BytesIO(file_bytes))

    raise ValueError("Unsupported file type. Please upload a CSV or Excel file.")


def missing_summary(df: pd.DataFrame) -> pd.DataFrame:
    """Build a per-column missing-value report."""
    missing = df.isna().sum()
    report = pd.DataFrame({
        "Column": df.columns,
        "Data Type": [str(dtype) for dtype in df.dtypes],
        "Missing Values": missing.values,
        "Missing Percentage (%)": (missing.values / max(len(df), 1) * 100).round(2),
        "Unique Values": [df[col].nunique(dropna=True) for col in df.columns],
    })
    return report


def display_download(df: pd.DataFrame, filename: str, label: str) -> None:
    """Display a CSV download button."""
    csv_bytes = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label=label,
        data=csv_bytes,
        file_name=filename,
        mime="text/csv",
        width="content",
    )


def make_fig(figsize=(10, 4)):
    return plt.subplots(figsize=figsize)


def display_schema_notes(roles: Dict[str, List[str]]) -> None:
    with st.expander("How AGNI classified your columns"):
        st.write("**Numerical features:**", roles["numeric"] or "None detected")
        st.write("**Categorical features:**", roles["categorical"] or "None detected")
        st.write("**Date/time features:**", roles["dates"] or "None detected")
        st.write("**Identifiers excluded from EDA:**", roles["identifiers"] or "None detected")
        st.write(
            "**High-cardinality text excluded from category charts:**",
            roles["high_cardinality_text"] or "None detected",
        )
        st.caption(
            "Identifiers (for example order_id and customer_id) are excluded from "
            "statistical analysis because their values identify records rather than "
            "measure a quantity. Review this classification for unusual datasets."
        )


# ---------------------------------------------------------------------
# Sidebar: data upload and cleaning options
# ---------------------------------------------------------------------

with st.sidebar:
    st.header("📂 Data Workspace")
    uploaded_file = st.file_uploader(
        "Upload your dataset",
        type=["csv", "xlsx", "xls"],
        help="AGNI currently accepts CSV and Excel files.",
    )
    st.divider()
    st.caption("Supported workflow")
    st.markdown(
        "1. Upload data\n"
        "2. Inspect quality\n"
        "3. Clean selected issues\n"
        "4. Explore patterns\n"
        "5. Download the prepared dataset"
    )

if uploaded_file is None:
    st.info("Upload a CSV or Excel file from the sidebar to start using AGNI.")
    st.markdown(
        """
        ### What AGNI does
        - **Data ingestion:** reads your uploaded dataset.
        - **Data quality:** checks missing values, duplicates, data types and uniqueness.
        - **Data cleaning:** lets you choose how to handle missing values and duplicates.
        - **EDA:** provides descriptive statistics, distributions, outlier screening,
          categorical analysis, date trends and correlation analysis.
        """
    )
    st.stop()

# Reload only when a different file is uploaded.
file_signature = (
    uploaded_file.name,
    hashlib.sha256(uploaded_file.getvalue()).hexdigest(),
)
if st.session_state.get("file_signature") != file_signature:
    try:
        loaded_df = load_dataset(uploaded_file)
        if loaded_df.empty:
            st.error("The uploaded file contains no rows.")
            st.stop()
        st.session_state["raw_df"] = loaded_df.copy()
        st.session_state["working_df"] = loaded_df.copy()
        st.session_state["file_signature"] = file_signature
        st.session_state["cleaning_log"] = None
    except Exception as exc:
        st.error(f"Could not read the uploaded file: {exc}")
        st.stop()

raw_df = st.session_state["raw_df"].copy()
working_df = st.session_state["working_df"].copy()

# Keep column labels safe and unique.
if not working_df.columns.is_unique:
    st.warning("Duplicate column names were detected. AGNI will make them unique.")
    seen = {}
    unique_names = []
    for original_name in working_df.columns:
        name = str(original_name)
        count = seen.get(name, 0)
        unique_names.append(name if count == 0 else f"{name}_{count}")
        seen[name] = count + 1
    working_df.columns = unique_names
    raw_df.columns = unique_names
    st.session_state["raw_df"] = raw_df.copy()
    st.session_state["working_df"] = working_df.copy()

if working_df.shape[1] == 0:
    st.error("The uploaded dataset has no columns.")
    st.stop()


# ---------------------------------------------------------------------
# Dataset overview
# ---------------------------------------------------------------------

st.header("📊 Dataset Overview")

rows, cols = working_df.shape
duplicates = int(working_df.duplicated().sum())
missing_total = int(working_df.isna().sum().sum())
memory_mb = working_df.memory_usage(deep=True).sum() / (1024 ** 2)

m1, m2, m3, m4, m5 = st.columns(5)
m1.metric("Total Rows", f"{rows:,}")
m2.metric("Total Columns", f"{cols:,}")
m3.metric("Duplicate Rows", f"{duplicates:,}")
m4.metric("Missing Values", f"{missing_total:,}")
m5.metric("Memory Usage", f"{memory_mb:.2f} MB")

with st.expander("Dataset preview", expanded=True):
    st.dataframe(working_df.head(10), width="stretch")

with st.expander("Dataset information"):
    info_df = pd.DataFrame({
        "Column": working_df.columns,
        "Data Type": [str(dtype) for dtype in working_df.dtypes],
        "Non-Null Count": [int(working_df[col].notna().sum()) for col in working_df.columns],
        "Unique Values": [int(working_df[col].nunique(dropna=True)) for col in working_df.columns],
    })
    st.dataframe(info_df, width="stretch")
    st.caption(f"Rows: {rows:,} · Columns: {cols:,} · Approximate memory: {memory_mb:.2f} MB")


# ---------------------------------------------------------------------
# Data quality report
# ---------------------------------------------------------------------

st.divider()
st.header("🔎 Data Quality Report")
quality = missing_summary(working_df)
st.dataframe(quality, width="stretch", hide_index=True)

quality_col1, quality_col2 = st.columns(2)
with quality_col1:
    if missing_total:
        st.warning(f"AGNI detected **{missing_total:,} missing values**.")
    else:
        st.success("No missing values detected.")
with quality_col2:
    if duplicates:
        st.warning(f"AGNI detected **{duplicates:,} duplicate rows**.")
    else:
        st.success("No duplicate rows detected.")

# Missing-value distribution chart (only columns with missing values).
missing_by_col = quality.loc[quality["Missing Values"] > 0].sort_values(
    "Missing Values", ascending=False
)
if not missing_by_col.empty:
    fig, ax = make_fig((10, 4))
    sns.barplot(data=missing_by_col, x="Missing Values", y="Column", ax=ax)
    ax.set_title("Missing Values by Column")
    ax.set_xlabel("Number of missing values")
    ax.set_ylabel("")
    st.pyplot(fig, width="stretch")
    plt.close(fig)


# ---------------------------------------------------------------------
# Data cleaning controls
# ---------------------------------------------------------------------

st.divider()
st.header("🧹 Data Cleaning")
st.markdown(
    "Choose the cleaning actions deliberately. AGNI does not automatically invent "
    "missing IDs or dates."
)

with st.form("cleaning_form"):
    missing_strategy = st.selectbox(
        "Missing-value strategy",
        [
            "Keep missing values",
            "Drop rows containing missing values",
            "Fill numeric columns with median and text columns with mode",
            "Fill numeric columns with mean and text columns with mode",
            "Fill numeric columns with 0 and text columns with mode",
        ],
    )
    remove_duplicates = st.checkbox("Remove duplicate rows", value=True)
    apply_cleaning = st.form_submit_button("Apply Data Cleaning", type="primary")

if apply_cleaning:
    cleaned = raw_df.copy()
    before_rows = len(cleaned)
    before_missing = int(cleaned.isna().sum().sum())
    before_duplicates = int(cleaned.duplicated().sum())

    if missing_strategy == "Drop rows containing missing values":
        cleaned = cleaned.dropna()
    elif missing_strategy.startswith("Fill numeric"):
        # Use inferred measurement columns only. IDs and date/time fields are
        # deliberately not imputed as though they were ordinary measurements.
        inferred = infer_schema(cleaned)
        numeric_cols = inferred["numeric"]
        categorical_cols = inferred["categorical"]

        for col in numeric_cols:
            numeric_values = pd.to_numeric(
                cleaned[col].astype(str).str.replace(",", "", regex=False),
                errors="coerce",
            )
            if not numeric_values.notna().any():
                continue
            if "median" in missing_strategy:
                fill_value = numeric_values.median()
            elif "mean" in missing_strategy:
                fill_value = numeric_values.mean()
            else:
                fill_value = 0
            cleaned[col] = numeric_values.fillna(fill_value)

        for col in categorical_cols:
            if cleaned[col].isna().any():
                modes = cleaned[col].mode(dropna=True)
                if not modes.empty:
                    cleaned[col] = cleaned[col].fillna(modes.iloc[0])

    if remove_duplicates:
        cleaned = cleaned.drop_duplicates()

    st.session_state["working_df"] = cleaned.copy()
    st.session_state["cleaning_log"] = {
        "before_rows": before_rows,
        "after_rows": len(cleaned),
        "before_missing": before_missing,
        "after_missing": int(cleaned.isna().sum().sum()),
        "duplicates_removed": before_duplicates if remove_duplicates else 0,
        "strategy": missing_strategy,
    }
    st.success("Data cleaning operation completed.")

working_df = st.session_state["working_df"].copy()
cleaning_log = st.session_state.get("cleaning_log")

if cleaning_log:
    st.caption(f"Applied strategy: {cleaning_log['strategy']}")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Rows Before", f"{cleaning_log['before_rows']:,}")
    c2.metric("Rows After", f"{cleaning_log['after_rows']:,}")
    c3.metric("Missing Values After", f"{cleaning_log['after_missing']:,}")
    c4.metric("Duplicates Removed", f"{cleaning_log['duplicates_removed']:,}")

    if cleaning_log["after_missing"] > 0:
        st.info(
            "Some missing values remain. This can be appropriate for identifiers, "
            "dates, or columns where automatic imputation would create misleading data."
        )

st.subheader("Cleaned Dataset Preview")
st.dataframe(working_df.head(10), width="stretch")
display_download(working_df, "agni_cleaned_dataset.csv", "⬇️ Download Cleaned Dataset")


# ---------------------------------------------------------------------
# EDA: role inference
# ---------------------------------------------------------------------

st.divider()
st.header("📈 Exploratory Data Analysis (EDA)")
st.markdown(
    "AGNI separates measurements, categories, identifiers and date/time fields so "
    "that charts are based on meaningful variables."
)

roles = infer_schema(working_df)
display_schema_notes(roles)

numeric_data = analysis_frame(working_df, roles["numeric"])
# Remove constant columns from numerical analysis.
numeric_cols = [
    col for col in numeric_data.columns
    if numeric_data[col].notna().sum() > 1 and numeric_data[col].nunique(dropna=True) > 1
]
numeric_data = numeric_data[numeric_cols]


# ---------------------------------------------------------------------
# 1. Descriptive statistics
# ---------------------------------------------------------------------

st.subheader("1. Descriptive Statistics")
if numeric_cols:
    descriptive = numeric_data.describe().T
    descriptive.insert(0, "Missing Values", working_df[numeric_cols].isna().sum())
    st.dataframe(descriptive.round(3), width="stretch")
else:
    st.info(
        "No suitable numerical measurement columns were detected. "
        "Identifier columns are intentionally excluded. If numeric values are stored "
        "as text, rename the column with a measurement term (such as price, amount, "
        "quantity or score) or convert it to a numeric type before uploading."
    )


# ---------------------------------------------------------------------
# 2. Numerical distributions
# ---------------------------------------------------------------------

st.subheader("2. Numerical Distribution Analysis")
if numeric_cols:
    selected_numeric = st.selectbox(
        "Select a numerical feature",
        numeric_cols,
        key="distribution_numeric_column",
    )
    values = numeric_data[selected_numeric].dropna()

    if not values.empty:
        fig, ax = make_fig((10, 4))
        sns.histplot(values, bins=min(40, max(8, int(np.sqrt(len(values))))),
                     kde=(len(values) > 2 and values.nunique() > 2), ax=ax)
        ax.set_title(f"Distribution of {selected_numeric}")
        ax.set_xlabel(selected_numeric)
        ax.set_ylabel("Frequency")
        st.pyplot(fig, width="stretch")
        plt.close(fig)

        fig, ax = make_fig((10, 2.8))
        sns.boxplot(x=values, ax=ax)
        ax.set_title(f"Boxplot of {selected_numeric}")
        st.pyplot(fig, width="stretch")
        plt.close(fig)

        st.caption(
            f"Valid observations: {len(values):,} · "
            f"Mean: {values.mean():,.3f} · Median: {values.median():,.3f} · "
            f"Standard deviation: {values.std():,.3f}"
        )
else:
    st.info("Numerical distribution is unavailable because no suitable numeric features were found.")


# ---------------------------------------------------------------------
# 3. Potential outlier detection (IQR)
# ---------------------------------------------------------------------

st.subheader("3. Potential Outlier Detection")
st.markdown(
    "AGNI uses the Interquartile Range (IQR) rule. Flagged values are potential "
    "outliers, not automatically incorrect records."
)

if numeric_cols:
    outlier_rows = []
    for col in numeric_cols:
        series = numeric_data[col].dropna()
        if len(series) < 4 or series.nunique() < 2:
            continue

        q1 = float(series.quantile(0.25))
        q3 = float(series.quantile(0.75))
        iqr = q3 - q1

        if iqr == 0:
            lower_bound = q1
            upper_bound = q3
        else:
            lower_bound = q1 - 1.5 * iqr
            upper_bound = q3 + 1.5 * iqr

        count = int(((series < lower_bound) | (series > upper_bound)).sum())
        outlier_rows.append({
            "Feature": col,
            "Potential Outliers": count,
            "Outlier Percentage (%)": round(count / len(series) * 100, 2),
            "Lower Bound": lower_bound,
            "Upper Bound": upper_bound,
        })

    if outlier_rows:
        outlier_report = pd.DataFrame(outlier_rows).sort_values(
            "Potential Outliers", ascending=False
        )
        st.dataframe(outlier_report.round(3), width="stretch", hide_index=True)

        selected_outlier_feature = st.selectbox(
            "Inspect potential outliers in",
            outlier_report["Feature"].tolist(),
            key="outlier_feature",
        )
        selected_row = outlier_report.loc[
            outlier_report["Feature"] == selected_outlier_feature
        ].iloc[0]
        outlier_mask = (
            (numeric_data[selected_outlier_feature] < selected_row["Lower Bound"])
            | (numeric_data[selected_outlier_feature] > selected_row["Upper Bound"])
        )
        flagged = working_df.loc[outlier_mask.fillna(False)].copy()

        left, right = st.columns(2)
        left.metric("Flagged Rows", f"{len(flagged):,}")
        right.metric(
            "Flagged Percentage",
            f"{selected_row['Outlier Percentage (%)']:.2f}%",
        )
        if not flagged.empty:
            st.dataframe(flagged.head(20), width="stretch")
            st.caption("Showing up to 20 flagged records. No records are deleted automatically.")
    else:
        st.info("Not enough valid variation to calculate IQR outlier bounds.")
else:
    st.info("No numerical features are available for IQR outlier detection.")


# ---------------------------------------------------------------------
# 4. Categorical data analysis
# ---------------------------------------------------------------------

st.subheader("4. Categorical Data Analysis")
if roles["categorical"]:
    selected_category = st.selectbox(
        "Select a categorical feature",
        roles["categorical"],
        key="categorical_column",
    )
    frequency = (
        working_df[selected_category]
        .fillna("Missing")
        .astype(str)
        .value_counts()
        .head(20)
        .rename_axis(selected_category)
        .reset_index(name="Count")
    )

    fig, ax = make_fig((10, max(3.5, min(7, len(frequency) * 0.35))))
    sns.barplot(data=frequency, x="Count", y=selected_category, ax=ax)
    ax.set_title(f"Most Frequent Categories in {selected_category}")
    ax.set_xlabel("Number of records")
    ax.set_ylabel("")
    st.pyplot(fig, width="stretch")
    plt.close(fig)

    st.markdown("**Category Frequency Table**")
    st.dataframe(frequency, width="stretch", hide_index=True)
else:
    st.info(
        "No low-cardinality categorical columns were detected. "
        "Identifier and high-cardinality text columns are intentionally excluded."
    )


# ---------------------------------------------------------------------
# 5. Date/time analysis
# ---------------------------------------------------------------------

st.subheader("5. Date & Time Analysis")
if roles["dates"]:
    selected_date = st.selectbox(
        "Select a date/time column",
        roles["dates"],
        key="date_column",
    )
    parsed_date, _ = safe_to_datetime(working_df[selected_date])
    valid_dates = parsed_date.dropna()

    if not valid_dates.empty:
        d1, d2, d3 = st.columns(3)
        d1.metric("Valid Dates", f"{len(valid_dates):,}")
        d2.metric("Earliest Date", valid_dates.min().strftime("%Y-%m-%d"))
        d3.metric("Latest Date", valid_dates.max().strftime("%Y-%m-%d"))

        date_counts = (
            valid_dates.dt.to_period("M")
            .value_counts()
            .sort_index()
        )
        date_counts.index = date_counts.index.astype(str)
        date_counts = date_counts.rename_axis("Month").reset_index(name="Records")

        fig, ax = make_fig((11, 4))
        sns.lineplot(data=date_counts, x="Month", y="Records", marker="o", ax=ax)
        ax.set_title(f"Records Over Time — {selected_date}")
        ax.set_xlabel("Month")
        ax.set_ylabel("Number of records")
        ax.tick_params(axis="x", rotation=45)
        st.pyplot(fig, width="stretch")
        plt.close(fig)

        with st.expander("Preview derived date/time features"):
            derived = pd.DataFrame(index=working_df.index)
            derived[f"{selected_date}_year"] = parsed_date.dt.year
            derived[f"{selected_date}_month"] = parsed_date.dt.month
            derived[f"{selected_date}_weekday"] = parsed_date.dt.day_name()
            derived[f"{selected_date}_hour"] = parsed_date.dt.hour
            st.dataframe(derived.head(10), width="stretch")
            st.caption(
                "Date parts are shown for temporal exploration, but are not mixed "
                "into the numerical-measurement outlier report or correlation matrix."
            )
    else:
        st.info("This column was identified as date/time-like, but no valid dates could be parsed.")
else:
    st.info("No date/time columns were detected in this dataset.")


# ---------------------------------------------------------------------
# 6. Correlation analysis
# ---------------------------------------------------------------------

st.subheader("6. Correlation Analysis")
st.markdown(
    "Correlation measures the strength and direction of a linear relationship "
    "between numerical measurements. Correlation does not prove causation."
)

if len(numeric_cols) >= 2:
    correlation = numeric_data[numeric_cols].corr(numeric_only=True)
    fig, ax = make_fig((max(8, len(numeric_cols) * 0.75),
                        max(6, len(numeric_cols) * 0.60)))
    sns.heatmap(
        correlation,
        annot=(len(numeric_cols) <= 12),
        cmap="coolwarm",
        center=0,
        vmin=-1,
        vmax=1,
        fmt=".2f",
        linewidths=0.4,
        ax=ax,
    )
    ax.set_title("Correlation Heatmap")
    plt.xticks(rotation=45, ha="right")
    plt.yticks(rotation=0)
    st.pyplot(fig, width="stretch")
    plt.close(fig)

    st.dataframe(correlation.round(3), width="stretch")
else:
    st.info(
        "At least two suitable numerical measurement columns are required for "
        "correlation analysis. IDs and date-part fields are not treated as measurements."
    )


# ---------------------------------------------------------------------
# Footer
# ---------------------------------------------------------------------

st.divider()
st.markdown("**🔥 AGNI** · Automated Generalized Nexus for Intelligence")
st.caption("From Raw Data to Reliable Intelligence.")
