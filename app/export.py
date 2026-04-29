import io
import pandas as pd
import streamlit as st
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

MAX_ROWS_IN_PDF = 100


def _build_pdf(df: pd.DataFrame, title: str) -> bytes:
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    story = []

    story.append(Paragraph(title, styles["Title"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph(f"Total rows: {len(df):,}", styles["Normal"]))
    story.append(Spacer(1, 12))

    display_df = df.head(MAX_ROWS_IN_PDF)
    data = [display_df.columns.tolist()] + display_df.astype(str).values.tolist()

    table = Table(data, repeatRows=1)
    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#003366")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f0f4f8")]),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ])
    )
    story.append(table)

    if len(df) > MAX_ROWS_IN_PDF:
        story.append(Spacer(1, 8))
        story.append(
            Paragraph(
                f"Note: Showing first {MAX_ROWS_IN_PDF} of {len(df):,} rows.",
                styles["Italic"],
            )
        )

    doc.build(story)
    return buffer.getvalue()


def render_export_button(df: pd.DataFrame):
    st.subheader("Export Report")
    pdf_bytes = _build_pdf(df, title="DataView Report")
    st.download_button(
        label="Download PDF Report",
        data=pdf_bytes,
        file_name="dataview_report.pdf",
        mime="application/pdf",
    )
