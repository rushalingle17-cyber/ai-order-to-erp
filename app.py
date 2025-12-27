import streamlit as st
import pandas as pd
from extractor import extract_order
from mapper import map_products
from validator import validate_order

st.set_page_config(page_title="AI Order to ERP", layout="wide")

st.title("AI Order → ERP (Pharma MVP)")

uploaded_file = st.file_uploader("Upload Order (PDF / Excel)", type=["pdf", "xlsx"])

if uploaded_file:
    st.success("File uploaded")

    extracted = extract_order(uploaded_file)
    mapped = map_products(extracted)
    validated, warnings = validate_order(mapped)

    st.subheader("Review Extracted Order")
    df = pd.DataFrame(validated)
    edited_df = st.data_editor(df, num_rows="dynamic")

    if warnings:
        st.warning("⚠️ Issues Found:")
        for w in warnings:
            st.write("-", w)

    if st.button("Generate ERP CSV"):
        edited_df.to_csv("outputs/erp_output.csv", index=False)
        st.success("ERP file generated")
        st.download_button(
            "Download ERP CSV",
            data=edited_df.to_csv(index=False),
            file_name="erp_output.csv",
            mime="text/csv"
        )
