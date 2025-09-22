import pandas as pd

# Load only the first 1000 rows
df = pd.read_csv("metadata.csv\metadata.csv", nrows=1000)

# 1. Check DataFrame dimensions (rows, columns)
print("DataFrame shape:", df.shape)

# 2. Identify data types of each column
print("\nColumn Data Types:")
print(df.dtypes)

# 3. Check for missing values in important columns
important_cols = ["title", "abstract", "publish_time"]  # pick based on your dataset
print("\nMissing Values:")
print(df[important_cols].isnull().sum())

# 4. Generate basic statistics for numerical columns
print("\nBasic Statistics:")
print(df.describe())
