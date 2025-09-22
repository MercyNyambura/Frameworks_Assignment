import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from wordcloud import WordCloud

# --- Title & description ---
st.title(" CORD-19 Metadata Explorer")
st.write("This app lets you explore the COVID-19 research metadata dataset (metadata.csv).")

# --- Load data ---
@st.cache_data
def load_data():
    df = pd.read_csv("metadata.csv\metadata.csv", low_memory=False)
    return df

df = load_data()

# --- Show sample of the data ---
st.subheader(" Sample Data")
st.dataframe(df.head())

# --- Data overview ---
st.subheader(" Data Overview")
st.write("Shape (rows, columns):", df.shape)
st.write("Column Types:")
st.write(df.dtypes)

# --- Missing values check ---
st.subheader(" Missing Values")
st.write(df.isnull().sum().sort_values(ascending=False).head(15))

# --- Interactive filters ---
st.sidebar.header(" Filters")
year = st.sidebar.selectbox("Select Year", sorted(df["publish_time"].dropna().str[:4].unique()))

filtered_df = df[df["publish_time"].astype(str).str.startswith(str(year))]

st.subheader(f" Publications in {year}")
st.write(filtered_df[["title", "journal", "publish_time"]].head(20))

# --- Visualization: Papers per year ---
st.subheader(" Publications Over Time")
df["year"] = pd.to_datetime(df["publish_time"], errors="coerce").dt.year
year_counts = df["year"].value_counts().sort_index()

fig, ax = plt.subplots()
year_counts.plot(kind="bar", ax=ax)
ax.set_title("Number of Publications per Year")
ax.set_xlabel("Year")
ax.set_ylabel("Count")
st.pyplot(fig)

# --- Visualization: Top Journals ---
st.subheader(" Top Journals")
top_journals = df["journal"].value_counts().head(10)

fig, ax = plt.subplots()
top_journals.plot(kind="barh", ax=ax)
ax.set_title("Top 10 Journals")
ax.set_xlabel("Number of Papers")
st.pyplot(fig)

# Word Cloud of Titles
st.subheader(" Word Cloud of Paper Titles")
titles = " ".join(df["title"].dropna().astype(str).tolist())
wordcloud = WordCloud(width=800, height=400, background_color="white").generate(titles)

fig, ax = plt.subplots(figsize=(10,5))
ax.imshow(wordcloud, interpolation="bilinear")
ax.axis("off")
st.pyplot(fig)

