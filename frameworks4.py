import pandas as pd

df = pd.read_csv("metadata.csv\metadata.csv", nrows=1000)
df.to_csv("metadata_small.csv", index=False)

# 1. Convert date columns to datetime format
if 'publish_time' in df.columns:
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors='coerce')  # invalid dates -> NaT

# 2. Extract year from publication date
if 'publish_time' in df.columns:
    df['publish_year'] = df['publish_time'].dt.year

# 3. Create new feature: abstract word count
if 'abstract' in df.columns:
    df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))

# Preview new columns
print(df[['publish_time', 'publish_year', 'abstract_word_count']].head())

# Save updated dataset
df.to_csv("C:/Users/Mercy K/Downloads/metadata_enriched.csv", index=False)
print("\n Enriched dataset saved as 'metadata_enriched.csv'")
