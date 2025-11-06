import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load cleaned data
df = pd.read_csv("./data/cleaned_ecommerce_data.csv")

print("Shape:", df.shape)
print("Columns:", df.columns.tolist())

# Check overall stats
print("\nBasic Dataset Info:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

# Check unique values
print("\nUnique Countries:", df['Country'].nunique())
print("Unique Customers:", df['CustomerID'].nunique())

top_products = (
    df.groupby('Description')['TotalPrice']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Products by Revenue:\n", top_products)

plt.figure(figsize=(10,5))
sns.barplot(x=top_products.values, y=top_products.index, palette="viridis")
plt.title("Top 10 Products by Revenue")
plt.xlabel("Revenue")
plt.ylabel("Product")
plt.tight_layout()
plt.show()

country_sales = (
    df[df['Country'] != 'United Kingdom']
    .groupby('Country')['TotalPrice']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Countries by Revenue:\n", country_sales)

plt.figure(figsize=(10,5))
sns.barplot(x=country_sales.values, y=country_sales.index, palette="coolwarm")
plt.title("Top 10 Countries by Revenue (Excl. UK)")
plt.xlabel("Revenue")
plt.ylabel("Country")
plt.tight_layout()
plt.show()

# Monthly revenue trend
monthly_revenue = (
    df.groupby(['Year', 'Month'])['TotalPrice']
    .sum()
    .reset_index()
)

monthly_revenue['YearMonth'] = (
    monthly_revenue['Year'].astype(str) + "-" + monthly_revenue['Month'].astype(str)
)

plt.figure(figsize=(12,5))
sns.lineplot(x='YearMonth', y='TotalPrice', data=monthly_revenue, marker="o")
plt.title("Monthly Revenue Trend")
plt.xticks(rotation=45)
plt.xlabel("Year-Month")
plt.ylabel("Total Revenue")
plt.tight_layout()
plt.show()

top_customers = (
    df.groupby('CustomerID')['TotalPrice']
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print("\nTop 10 Customers by Total Spend:\n", top_customers)

plt.figure(figsize=(10,5))
sns.barplot(x=top_customers.values, y=top_customers.index, palette="magma")
plt.title("Top 10 Customers by Total Spend")
plt.xlabel("Total Spend")
plt.ylabel("Customer ID")
plt.tight_layout()
plt.show()

# Save top products and country insights
top_products.to_csv("./data/top_products.csv")
country_sales.to_csv("./data/top_countries.csv")
top_customers.to_csv("./data/top_customers.csv")

print("\n✅ Aggregated insights saved in data/ folder!")
