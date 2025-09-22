import pandas as pd

df = pd.read_csv("metadata.csv\metadata.csv", nrows=1000)
df.to_csv("metadata_small.csv", index=False)

print(df.shape)




 #Display the first few rows
print("First 5 rows of the dataset:")
print(df.head())

# Check the structure (columns, data types, non-null counts)
print("\nDataset info:")
print(df.info())

# Quick statistical summary for numerical columns
print("\nSummary statistics:")
print(df.describe())
