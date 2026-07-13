import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="Sales Analytics Dashboard",
    layout="wide"
)

st.title("📊 Deep Dive Sales Analytics Dashboard")

# -----------------------------
# LOAD DATA
# -----------------------------
@st.cache_data
def load_data():
    df = pd.read_csv("sales_data.csv")
    df["Date"] = pd.to_datetime(df["Date"])
    return df

df = load_data()

# -----------------------------
# SIDEBAR FILTERS
# -----------------------------
st.sidebar.header("Filters")

regions = st.sidebar.multiselect(
    "Select Region",
    options=df["Region"].unique(),
    default=df["Region"].unique()
)

categories = st.sidebar.multiselect(
    "Select Category",
    options=df["Category"].unique(),
    default=df["Category"].unique()
)

filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories))
]

# -----------------------------
# KPI SECTION
# -----------------------------
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
avg_sales = filtered_df["Sales"].mean()

col1, col2, col3 = st.columns(3)

col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Total Profit", f"${total_profit:,.0f}")
col3.metric("Average Sales", f"${avg_sales:,.0f}")

# -----------------------------
# SALES TREND
# -----------------------------
daily_sales = (
    filtered_df
    .groupby("Date")["Sales"]
    .sum()
    .reset_index()
)

fig_trend = px.line(
    daily_sales,
    x="Date",
    y="Sales",
    title="Sales Trend Over Time",
    markers=True
)

st.plotly_chart(fig_trend, use_container_width=True)

# -----------------------------
# REGION ANALYSIS
# -----------------------------
region_sales = (
    filtered_df
    .groupby("Region")["Sales"]
    .sum()
    .reset_index()
)

fig_region = px.bar(
    region_sales,
    x="Region",
    y="Sales",
    color="Region",
    title="Sales by Region"
)

st.plotly_chart(fig_region, use_container_width=True)

# -----------------------------
# CATEGORY ANALYSIS
# -----------------------------
category_sales = (
    filtered_df
    .groupby("Category")["Sales"]
    .sum()
    .reset_index()
)

fig_category = px.pie(
    category_sales,
    names="Category",
    values="Sales",
    title="Category Contribution"
)

st.plotly_chart(fig_category, use_container_width=True)

# -----------------------------
# PROFITABILITY ANALYSIS
# -----------------------------
fig_scatter = px.scatter(
    filtered_df,
    x="Sales",
    y="Profit",
    color="Category",
    size="Profit",
    hover_data=["Region"],
    title="Sales vs Profit Analysis"
)

st.plotly_chart(fig_scatter, use_container_width=True)

# -----------------------------
# DATA TABLE
# -----------------------------
st.subheader("Detailed Dataset")

st.dataframe(
    filtered_df.sort_values("Date", ascending=False),
    use_container_width=True
)

# -----------------------------
# INSIGHTS SECTION
# -----------------------------
st.subheader("Automated Insights")

top_region = (
    region_sales.sort_values(
        "Sales",
        ascending=False
    ).iloc[0]["Region"]
)

top_category = (
    category_sales.sort_values(
        "Sales",
        ascending=False
    ).iloc[0]["Category"]
)

st.write(f"✅ Best Performing Region: **{top_region}**")
st.write(f"✅ Best Performing Category: **{top_category}**")
st.write(f"✅ Total Sales Generated: **${total_sales:,.0f}**")
st.write(f"✅ Total Profit Generated: **${total_profit:,.0f}**")