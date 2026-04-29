import os
import pandas as pd
import streamlit as st

MAX_FILE_SIZE_MB = 50


def _validate_file(uploaded_file) -> bool:
    ext = os.path.splitext(uploaded_file.name)[1].lower()
    if ext != ".csv":
        st.error("Only CSV files are allowed.")
        return False
    size_mb = uploaded_file.size / (1024 * 1024)
    if size_mb > MAX_FILE_SIZE_MB:
        st.error(f"File too large. Maximum size is {MAX_FILE_SIZE_MB}MB.")
        return False
    return True


def load_csv(uploaded_file) -> pd.DataFrame | None:
    if not _validate_file(uploaded_file):
        return None
    try:
        df = pd.read_csv(uploaded_file)
        df.columns = [str(col).strip() for col in df.columns]
        return df
    except Exception:
        st.error("Could not read the CSV file. Check that it has column headers and valid data.")
        return None


def get_date_columns(df: pd.DataFrame) -> list[str]:
    date_cols = []
    for col in df.columns:
        if "date" in col.lower() or "time" in col.lower():
            try:
                pd.to_datetime(df[col])
                date_cols.append(col)
            except Exception:
                pass
    return date_cols


def get_categorical_columns(df: pd.DataFrame) -> list[str]:
    return [col for col in df.columns if df[col].dtype == object]


def apply_filters(
    df: pd.DataFrame,
    date_col: str | None,
    date_range: tuple | None,
    category_col: str | None,
    category_values: list | None,
) -> pd.DataFrame:
    filtered = df.copy()

    if date_col and date_range and len(date_range) == 2:
        filtered[date_col] = pd.to_datetime(filtered[date_col])
        start, end = date_range
        filtered = filtered[
            (filtered[date_col] >= pd.Timestamp(start))
            & (filtered[date_col] <= pd.Timestamp(end))
        ]

    if category_col and category_values:
        filtered = filtered[filtered[category_col].isin(category_values)]

    return filtered
