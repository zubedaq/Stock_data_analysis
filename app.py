import streamlit as st
import pandas as pd

st.title("📦 Inventory Stock Analysis Dashboard")

df = pd.read_csv("outputs/processed_stock_data.csv")

st.write("Dataset Preview")
st.dataframe(df)

st.write("Stock Summary")
summary = df["stock_alert"].value_counts()
st.bar_chart(summary)
