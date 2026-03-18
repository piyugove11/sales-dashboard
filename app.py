import streamlit as st
import pandas as pd

# load data
df = pd.read_csv("sales.csv")

# title
st.title("📊 Sales Dashboard")

# sidebar filter
st.sidebar.title("Filter Panel")
region = st.sidebar.selectbox("Select Region", df["Region"].unique())

# filter data
filtered_df = df[df["Region"] == region]

# show data
st.write("Filtered Data", filtered_df)

# KPI cards
col1, col2 = st.columns(2)
col1.metric("Total Sales", filtered_df["Sales"].sum())
col2.metric("Total Profit", filtered_df["Profit"].sum())

# bar chart
st.bar_chart(filtered_df.groupby("Product")["Sales"].sum())

# line chart
st.line_chart(df.groupby("Date")["Sales"].sum())