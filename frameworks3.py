import pandas as pd

df = pd.read_csv("metadata.csv\metadata.csv", nrows=1000)
df.to_csv("metadata_small.csv", index=False)

# 1. Identify columns with many missing values
missing_report = df.isnull().sum().sort_values(ascending=False)
print("Missing Values Report:")
print(missing_report.head(10))  # Show top 10 columns with missing values

# 2. Decide how to handle missing values

# Example strategy:
# - Drop columns with more than 50% missing values
threshold = len(df) * 0.5
df_cleaned = df.dropna(axis=1, thresh=threshold)

# - Drop rows missing critical fields (e.g., 'title', 'abstract')
df_cleaned = df_cleaned.dropna(subset=['title', 'abstract'])

# - Fill missing values in certain columns (example: fill missing publish_time with "Unknown")
if 'publish_time' in df_cleaned.columns:
    df_cleaned['publish_time'] = df_cleaned['publish_time'].fillna("Unknown")

# 3. Verify cleaned dataset
print("\nShape before cleaning:", df.shape)
print("Shape after cleaning:", df_cleaned.shape)

# 4. Save cleaned dataset
df_cleaned.to_csv("C:/Users/Mercy K/Downloads/metadata_cleaned.csv", index=False)
print("\n Cleaned dataset saved as 'metadata_cleaned.csv'")
