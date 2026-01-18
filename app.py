import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sales Dashboard", layout="wide")

@st.cache_data
def load_data():
    df = pd.read_csv("Data/sales_data.csv")
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    return df


df = load_data()

st.title("Sales Dashboard")
st.write("Dataset preview")
st.dataframe(df.head())
st.subheader("Data Info (Debug)")
df["Date"] = pd.to_datetime(df["Date"])
st.sidebar.header("Filters")

region = st.sidebar.multiselect(
    "Region",
    df["Region"].unique(),
    default=df["Region"].unique()
)

category = st.sidebar.multiselect(
    "Category",
    df["Category"].unique(),
    default=df["Category"].unique()
)

filtered_df = df[
    (df["Region"].isin(region)) &
    (df["Category"].isin(category))
]
col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Total Revenue", f"{filtered_df['Revenue'].sum():,.0f}")

with col2:
    st.metric("Total Profit", f"{filtered_df['Profit'].sum():,.0f}")

with col3:
    st.metric("Units Sold", int(filtered_df["Units_Sold"].sum()))


import matplotlib.pyplot as plt

st.subheader("Monthly Revenue Trend")

filtered_df = filtered_df.copy()
filtered_df["Month"] = filtered_df["Date"].dt.strftime("%Y-%m")

monthly_revenue = (
    filtered_df
    .groupby("Month", as_index=False)["Revenue"]
    .sum()
)

fig, ax = plt.subplots()
ax.plot(monthly_revenue["Month"], monthly_revenue["Revenue"], marker="o")

ax.set_title("Revenue Over Time")
ax.set_xlabel("Month")
ax.set_ylabel("Revenue")
ax.tick_params(axis="x", rotation=45)

st.pyplot(fig)



st.subheader("Profit by Region")

profit_by_region = (
    filtered_df
    .groupby("Region")["Profit"]
    .sum()
)

fig, ax = plt.subplots()
profit_by_region.plot(kind="bar", ax=ax)

ax.set_title("Profit by Region")
ax.set_xlabel("Region")
ax.set_ylabel("Profit")

st.pyplot(fig)

st.subheader("Filtered Data Preview")
st.dataframe(filtered_df.head(10))
filtered_df = filtered_df.copy()
filtered_df["Month"] = filtered_df["Date"].dt.to_period("M").dt.to_timestamp()

st.subheader("Revenue by Category")

revenue_category = (
    filtered_df
    .groupby("Category")["Revenue"]
    .sum()
    .sort_values(ascending=False)
)

fig, ax = plt.subplots()
revenue_category.plot(kind="bar", ax=ax)

ax.set_title("Revenue by Category")
ax.set_xlabel("Category")
ax.set_ylabel("Revenue")

st.pyplot(fig)

st.subheader("Top 5 Products by Profit")

top_products = (
    filtered_df
    .groupby("Product")["Profit"]
    .sum()
    .sort_values(ascending=False)
    .head(5)
)

fig, ax = plt.subplots()
top_products.plot(kind="barh", ax=ax)

ax.set_title("Top 5 Profitable Products")
ax.set_xlabel("Profit")
ax.set_ylabel("Product")

st.pyplot(fig)
