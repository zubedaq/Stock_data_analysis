import streamlit as st
import pandas as pd

st.title("📦 Inventory Stock Analysis Dashboard")

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Stock Analysis Dashboard")

# Data
data = [
    {"area":"400001","store_id":"BLK_101","product":"Mango Oatmeal","stock_status":"Full","stock_count":45,"price":199},
    {"area":"400001","store_id":"BLK_102","product":"Mango Oatmeal","stock_status":"Low","stock_count":15,"price":205},
    {"area":"400001","store_id":"BLK_103","product":"Mango Oatmeal","stock_status":"OOS","stock_count":0,"price":199},
    {"area":"201301","store_id":"BLK_201","product":"Mango Oatmeal","stock_status":"Full","stock_count":60,"price":189},
    {"area":"201301","store_id":"BLK_202","product":"Mango Oatmeal","stock_status":"Low","stock_count":20,"price":195},
    {"area":"201301","store_id":"BLK_203","product":"Mango Oatmeal","stock_status":"OOS","stock_count":0,"price":199}
]

df = pd.DataFrame(data)

# DOI
average_daily_sales = 10
df["DOI"] = df["stock_count"] / average_daily_sales

# Stock Alert
def stock_alert(row):
    if row["stock_count"] == 0:
        return "OOS"
    elif row["DOI"] < 3:
        return "Low"
    else:
        return "OK"

df["stock_alert"] = df.apply(stock_alert, axis=1)

# Show Data
st.subheader("Data Table")
st.dataframe(df)

# Summary
summary = df.groupby(["area", "stock_alert"]).size().unstack().fillna(0)

st.subheader("Stock Summary")
st.write(summary)

# Plot
fig, ax = plt.subplots()
summary.plot(kind="bar", stacked=True, ax=ax)

plt.title("Stock Status by Area")
plt.xlabel("Area")
plt.ylabel("Number of Stores")

st.pyplot(fig)

st.write("Dataset Preview")
st.dataframe(df)

st.write("Stock Summary")
summary = df["stock_alert"].value_counts()
st.bar_chart(summary)
