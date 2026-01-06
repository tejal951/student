
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Student Marks Analysis", layout="wide")

st.title("📊 Student Marks Analysis App")

# Upload CSV
uploaded_file = st.file_uploader("Upload Student Marks CSV", type=["csv"])

if uploaded_file is not None:
    # Read CSV
    df = pd.read_csv(uploaded_file)

    st.subheader("📄 Student Marks Database")
    st.dataframe(df)

    # Average, Highest, Lowest
    avg_marks = df["Marks"].mean()
    max_marks = df["Marks"].max()
    min_marks = df["Marks"].min()

    col1, col2, col3 = st.columns(3)
    col1.metric("📈 Average Marks", f"{avg_marks:.2f}")
    col2.metric("🏆 Highest Marks", max_marks)
    col3.metric("📉 Lowest Marks", min_marks)

    # Filter by Subject
    st.subheader("🎯 Filter by Subject")