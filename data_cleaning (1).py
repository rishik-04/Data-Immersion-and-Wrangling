import pandas as pd

# Load dataset
df = pd.read_csv("Sample - Superstore (1).csv")

# Display first rows
print(df.head())

# Dataset information
print(df.info())

# Missing values
print(df.isnull().sum())

# Duplicate rows
print(df.duplicated().sum())

# Remove duplicates
df = df.drop_duplicates()

# Convert date columns
df["Order Date"] = pd.to_datetime(df["Order Date"])
df["Ship Date"] = pd.to_datetime(df["Ship Date"])

# Clean text columns
text_columns = df.select_dtypes(include='object').columns

for col in text_columns:
    df[col] = df[col].str.strip()

# Feature Engineering
df["Processing Days"] = (
    df["Ship Date"] - df["Order Date"]
).dt.days

# Save cleaned dataset
df.to_csv("cleaned_superstore.csv", index=False)

print("Data Cleaning Completed!")
