import pandas as pd
import streamlit as st

st.title("Basic AI Excel Cleaner")

upload_file = st.file_uploader("Upload CSV or Excel File", type=["csv", "xlsx", "xls", "xlsm"])

if upload_file is not None:

    # Read CSV
    if upload_file.name.endswith(".csv"):
        df = pd.read_csv(upload_file)

    # Read Excel
    elif upload_file.name.endswith((".xlsx", ".xls", ".xlsm")):
        df = pd.read_excel(upload_file)

    # Show original data
    st.subheader("Original Data")
    st.dataframe(df)

    # Copy dataframe
    cleaned_df = df.copy()

    # Remove duplicates
    cleaned_df.drop_duplicates(inplace=True)

    # Fill missing values
    for col in cleaned_df.columns:

        if pd.api.types.is_numeric_dtype(cleaned_df[col]):
            cleaned_df[col] = cleaned_df[col].fillna(cleaned_df[col].mean())

        else:
            cleaned_df[col] = cleaned_df[col].fillna("Unknown")

    # Show cleaned data
    st.subheader("Cleaned Data")
    st.dataframe(cleaned_df)

    # Download cleaned CSV
    csv = cleaned_df.to_csv(index=False).encode("utf-8")

    st.download_button(label="Download Cleaned File", data=csv, file_name="cleaned_data.csv", mime="text/csv")