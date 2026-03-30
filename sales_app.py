import streamlit as st
import pandas as pd

# -------------------------------
# Task 1: Title & Description
# -------------------------------
st.title("📊 Sales Summary Dashboard")
st.subheader("Simple interactive app to filter sales by category")

# -------------------------------
# Task 1: Create Dataset
# -------------------------------
data = {
    "Product": ["Laptop", "Phone", "Tablet", "Shoes", "Watch", "Headphones"],
    "Category": ["Electronics", "Electronics", "Electronics", "Fashion", "Fashion", "Electronics"],
    "Sales": [1200, 800, 450, 300, 200, 150]
}

df = pd.DataFrame(data)

# -------------------------------
# Task 2: Sidebar Filter
# -------------------------------
st.sidebar.header("Filter Options")

category = st.sidebar.selectbox(
    "Select Category",
    options=df["Category"].unique()
)

# -------------------------------
# Filter Data
# -------------------------------
filtered_df = df[df["Category"] == category]

# -------------------------------
# Display Table
# -------------------------------
st.write(f"### Showing data for: {category}")
st.dataframe(filtered_df)

# -------------------------------
# Line Chart
# -------------------------------
st.write("### Sales Trend")
st.line_chart(filtered_df["Sales"])