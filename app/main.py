import os
import sys

sys.path.insert(0, os.path.dirname(__file__))

from dotenv import load_dotenv

load_dotenv()

import streamlit as st

from auth import logout, require_login
from charts import render_charts, render_table
from data import apply_filters, get_categorical_columns, get_date_columns, load_csv
from export import render_export_button

st.set_page_config(page_title="DataView", page_icon="📊", layout="wide")

require_login()

with st.sidebar:
    st.title("📊 DataView")
    st.markdown("---")

    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])

    st.markdown("---")
    st.subheader("Filters")

    date_col = None
    date_range = None
    category_col = None
    category_values = None

    if st.button("Logout", use_container_width=True):
        logout()

st.title("DataView Dashboard")

if uploaded_file is None:
    st.info("Upload a CSV file in the sidebar to get started.")
    st.stop()

df = load_csv(uploaded_file)
if df is None:
    st.stop()

# Build sidebar filters now that we have data
with st.sidebar:
    date_cols = get_date_columns(df)
    if date_cols:
        import pandas as pd

        date_col = st.selectbox("Date column", ["None"] + date_cols)
        if date_col != "None":
            df[date_col] = pd.to_datetime(df[date_col])
            min_date = df[date_col].min().date()
            max_date = df[date_col].max().date()
            date_range = st.date_input(
                "Date range",
                value=(min_date, max_date),
                min_value=min_date,
                max_value=max_date,
            )
        else:
            date_col = None

    cat_cols = get_categorical_columns(df)
    if cat_cols:
        category_col = st.selectbox("Filter by category", ["None"] + cat_cols)
        if category_col != "None":
            all_values = df[category_col].dropna().unique().tolist()
            category_values = st.multiselect(
                "Select values", options=all_values, default=all_values
            )
        else:
            category_col = None

filtered_df = apply_filters(df, date_col, date_range, category_col, category_values)

if filtered_df.empty:
    st.warning("No data matches the current filters. Adjust the filters in the sidebar.")
    st.stop()

render_charts(filtered_df)
st.markdown("---")
render_table(filtered_df)
st.markdown("---")
render_export_button(filtered_df)
