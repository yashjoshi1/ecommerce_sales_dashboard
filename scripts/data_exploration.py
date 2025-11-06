import pandas as pd

# Load dataset
df = pd.read_csv("./data/data.csv", encoding='ISO-8859-1')

# Basic overview
print("Shape:", df.shape)
print("\nColumns:", df.columns.tolist())

# Data info
print("\n--- Data Info ---")
print(df.info())

# Summary statistics
print("\n--- Summary ---")
print(df.describe())

# Missing values
print("\n--- Missing Values ---")
print(df.isnull().sum())
