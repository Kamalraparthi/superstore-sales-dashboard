import streamlit as st
import pandas as pd

st.set_page_config(page_title="Superstore Sales Dashboard", layout="wide") 

st.title("Superstore Sales Dashboard")

@st.cache_data
def load_data():
    df = pd.read_csv("train.csv")
    df["Order Date"] = pd.to_datetime(df["Order Date"], errors="coerce")
    df["year"] = df["Order Date"].dt.year
    return df
df = load_data()


st.sidebar.header("Filters")
year = st.sidebar.selectbox("Select year", sorted(df["year"].dropna().unique()))
region = st.sidebar.multiselect("Seclect Region", df["Region"].unique(), default=df["Region"].unique())
category = st.sidebar.multiselect("Select Category", df["Category"].unique(), default=df["Category"].unique())

filtered_df = df[
    (df["year"] == year) &
    (df["Region"].isin(region)) &
    (df["Category"].isin(category))
]

total_sales = filtered_df["Sales"].sum()
avg_sales = filtered_df["Sales"].mean()
num_orders = filtered_df["Order ID"].nunique()
num_customers = filtered_df["Customer ID"].nunique()

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Sales", f"${total_sales:,.0f}")
col2.metric("Avg Sales", f"${avg_sales:,.2f}")
col3.metric("Orders", num_orders)
col4.metric("Customers", num_customers)

st.markdown("---")


st.subheader("Sales Analysis")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### Sales by Region")
    sales_by_region = filtered_df.groupby("Region")["Sales"].sum().sort_values(ascending=False)
    st.bar_chart(sales_by_region)

with col2:
    st.markdown("### Sales by Category")
    sales_by_category = filtered_df.groupby("Category")["Sales"].sum().sort_values(ascending=False)
    st.bar_chart(sales_by_category)

st.markdown("### Sales Trend Over Time")
sales_over_time = filtered_df.groupby("Order Date")["Sales"].sum()
st.line_chart(sales_over_time)


st.subheader("preview dataset")
st.dataframe(filtered_df.head(10))