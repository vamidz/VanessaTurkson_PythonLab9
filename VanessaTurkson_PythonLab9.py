import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 Patient Admission Trends Dashboard")

# 1. File uploader
uploaded_file = st.file_uploader("Upload Hospital Admissions CSV File", type=["csv"])

if uploaded_file is not None:
    # Read uploaded CSV
    df = pd.read_csv(uploaded_file)

    # 2. Display head and tail
    st.subheader("Dataset Preview (First 5 Rows)")
    st.dataframe(df.head())

    st.subheader("Dataset Preview (Last 5 Rows)")
    st.dataframe(df.tail())

    # 3. Summary statistics
    st.subheader("Summary Statistics")
    st.write(df.describe())

    # 4. Calculate admissions per month
    st.subheader("Monthly Admission Counts")

    # Convert D.O.A column to datetime
    df["D.O.A"] = pd.to_datetime(df["D.O.A"], dayfirst=True, errors="coerce")

    # Extract month names
    df["Month"] = df["D.O.A"].dt.month_name()

    # Count admissions per month
    monthly_counts = df["Month"].value_counts().sort_index()
    st.write(monthly_counts)

    # 5. Visualization
    st.subheader("Admissions Per Month Chart")

    fig, ax = plt.subplots(figsize=(10, 5))
    monthly_counts.plot(kind="bar", ax=ax)
    ax.set_xlabel("Month")
    ax.set_ylabel("Number of Admissions")
    ax.set_title("Monthly Admission Trends")
    st.pyplot(fig)

else:
    st.info("Please upload the hospital admissions CSV file to begin.")