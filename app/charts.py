import pandas as pd
import plotly.express as px
import streamlit as st


def render_charts(df: pd.DataFrame):
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    categorical_cols = df.select_dtypes(include="object").columns.tolist()

    if not numeric_cols:
        st.info("No numeric columns found — upload a CSV with numeric values to see charts.")
        return

    st.subheader("Charts")

    col1, col2, col3 = st.columns(3)

    with col1:
        y_col = st.selectbox("Value to chart", numeric_cols, key="y_col")
    with col2:
        x_col_options = ["None"] + categorical_cols
        x_col = st.selectbox("Group by", x_col_options, key="x_col")
        x_col = None if x_col == "None" else x_col
    with col3:
        chart_type = st.selectbox("Chart type", ["Bar", "Line", "Area"], key="chart_type")

    try:
        if chart_type == "Bar":
            if x_col:
                grouped = df.groupby(x_col)[y_col].sum().reset_index()
                fig = px.bar(grouped, x=x_col, y=y_col, title=f"{y_col} by {x_col}")
            else:
                fig = px.bar(df, y=y_col, title=y_col)
        elif chart_type == "Line":
            fig = px.line(df, y=y_col, x=x_col, title=y_col)
        else:
            fig = px.area(df, y=y_col, x=x_col, title=y_col)

        st.plotly_chart(fig, use_container_width=True)
    except Exception:
        st.error("Could not generate chart. Try a different column combination.")


def render_table(df: pd.DataFrame):
    st.subheader("Data Table")
    st.dataframe(df, use_container_width=True)
    st.caption(f"{len(df):,} rows × {len(df.columns)} columns")
