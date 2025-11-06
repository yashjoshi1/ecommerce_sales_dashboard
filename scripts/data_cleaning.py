import pandas as pd

# Load dataset
df = pd.read_csv("./data/data.csv", encoding='ISO-8859-1')

print("Original shape:", df.shape)
print("Columns:", df.columns.tolist())

# Check missing values
print("\nMissing values before cleaning:")
print(df.isnull().sum())

# Drop rows where CustomerID is missing
df = df.dropna(subset=['CustomerID'])

print("\nShape after removing missing CustomerID:", df.shape)

# Remove negative or zero Quantity or UnitPrice (returns or invalid entries)
df = df[(df['Quantity'] > 0) & (df['UnitPrice'] > 0)]

print("\nShape after removing invalid rows:", df.shape)

# Convert InvoiceDate to datetime
df['InvoiceDate'] = pd.to_datetime(df['InvoiceDate'])

# Confirm conversion
print("\nData types after conversion:")
print(df.dtypes)

# Add TotalPrice column
df['TotalPrice'] = df['Quantity'] * df['UnitPrice']

# Extract date features
df['Year'] = df['InvoiceDate'].dt.year
df['Month'] = df['InvoiceDate'].dt.month
df['Day'] = df['InvoiceDate'].dt.day
df['Hour'] = df['InvoiceDate'].dt.hour
df['Weekday'] = df['InvoiceDate'].dt.day_name()

print("\nAdded new columns successfully!")

duplicates = df.duplicated().sum()
print(f"\nDuplicate rows found: {duplicates}")

# Remove duplicates
df = df.drop_duplicates()

# Save cleaned data
df.to_csv("./data/cleaned_ecommerce_data.csv", index=False)
print("\n✅ Cleaned data saved to 'data/cleaned_ecommerce_data.csv'")
