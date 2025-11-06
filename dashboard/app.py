import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(page_title="E-Commerce Sales Dashboard", layout="wide")

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv("../data/cleaned_ecommerce_data.csv")
    df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])
    return df

df = load_data()

# Sidebar filters
st.sidebar.header("Filter Options")

countries = st.sidebar.multiselect(
    "Select Country",
    options=sorted(df['Country'].unique()),
    default=["United Kingdom"]
)

start_date = st.sidebar.date_input("Start Date", df['InvoiceDate'].min())
end_date = st.sidebar.date_input("End Date", df['InvoiceDate'].max())

# Apply filters
filtered_df = df[
    (df['Country'].isin(countries)) &
    (df['InvoiceDate'].dt.date >= start_date) &
    (df['InvoiceDate'].dt.date <= end_date)
]

st.title("📊 E-Commerce Sales Dashboard")

# KPIs
total_sales = filtered_df['TotalPrice'].sum()
total_orders = filtered_df['InvoiceNo'].nunique()
total_customers = filtered_df['CustomerID'].nunique()

col1, col2, col3 = st.columns(3)
col1.metric("Total Revenue (£)", f"{total_sales:,.2f}")
col2.metric("Total Orders", total_orders)
col3.metric("Unique Customers", total_customers)

st.markdown("---")

# Top Products
st.subheader("🏆 Top 10 Products by Revenue")
top_products = (
    filtered_df.groupby('Description')['TotalPrice']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

fig1, ax1 = plt.subplots(figsize=(10, 5))
sns.barplot(x=top_products.values, y=top_products.index,hue=top_products.index, palette="viridis", ax=ax1)
st.pyplot(fig1)

# Monthly Trend
st.subheader("📈 Monthly Revenue Trend")
    
monthly_revenue = (
    filtered_df.groupby(pd.Grouper(key='InvoiceDate', freq='ME'))['TotalPrice']
    .sum()
    .reset_index()
)

fig2, ax2 = plt.subplots(figsize=(12, 5))
sns.lineplot(data=monthly_revenue, x='InvoiceDate', y='TotalPrice', marker='o', ax=ax2)
st.pyplot(fig2)

# Country Breakdown
st.subheader("🌍 Revenue by Country")

country_sales = (
    filtered_df.groupby('Country')['TotalPrice']
    .sum()
    .sort_values(ascending=False)
)

fig3, ax3 = plt.subplots(figsize=(10, 5))
sns.barplot(x=country_sales.values, y=country_sales.index,hue=country_sales.index, palette="coolwarm", ax=ax3)
st.pyplot(fig3)
