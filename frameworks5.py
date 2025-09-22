
import os
import re
from collections import Counter
import seaborn

import pandas as pd
import matplotlib.pyplot as plt


file_path = "metadata.csv\metadata.csv"   
SAMPLE_N = 10000 
FIG_DIR = "figures"
os.makedirs(FIG_DIR, exist_ok=True)

# Small stopword set for title token filtering (extend if needed)
STOPWORDS = {
    "the", "and", "for", "with", "a", "an", "of", "in", "on", "to", "by", "from",
    "is", "are", "this", "that", "be", "as", "at", "we", "our", "using", "use"
}

read_kwargs = {"low_memory": False}
if SAMPLE_N:
    read_kwargs["nrows"] = SAMPLE_N

try:
    df = pd.read_csv(file_path, **read_kwargs)
except FileNotFoundError:
    raise SystemExit(f"File not found: {file_path} — make sure the path is correct.")
except pd.errors.EmptyDataError:
    raise SystemExit("CSV is empty.")
except Exception as e:
    raise SystemExit(f"Error reading CSV: {e}")

if df.empty:
    raise SystemExit("DataFrame is empty after loading — nothing to analyze.")

print(f"Loaded data: {df.shape[0]} rows x {df.shape[1]} columns")



if "publish_time" in df.columns:
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    df["publish_year"] = df["publish_time"].dt.year
elif "publish_year" in df.columns:
    df["publish_year"] = pd.to_numeric(df["publish_year"], errors="coerce")
else:
    # create empty publish_year column
    df["publish_year"] = pd.NA


papers_per_year = (
    df["publish_year"]
    .dropna()
    .astype(int)
    .value_counts()
    .sort_index()
)
print("\nPapers per year (sample):")
print(papers_per_year.head(10))


journal_candidates = ["journal", "journal_name", "journal_title", "source_x", "publisher"]
journal_col = next((c for c in journal_candidates if c in df.columns), None)

if journal_col:
    top_journals = df[journal_col].dropna().value_counts().head(20)
    print(f"\nTop journals (by column '{journal_col}'):")
    print(top_journals.head(10))
else:
    top_journals = pd.Series(dtype=int)
    print("\nNo journal-like column found (checked: {})".format(", ".join(journal_candidates)))


title_freq = Counter()
if "title" in df.columns:
    # join all titles (lowercased), tokenize with regex \w+
    titles = df["title"].dropna().astype(str).str.lower()
    # optionally sample if huge
    combined = " ".join(titles.tolist())
    words = re.findall(r"\w+", combined)
    # filter stopwords and short tokens
    filtered = [w for w in words if w not in STOPWORDS and len(w) > 2]
    title_freq = Counter(filtered)
    top_title_words = title_freq.most_common(30)
    print("\nTop title words (sample):")
    print(top_title_words[:15])
else:
    print("\nNo 'title' column present — skipping title word frequency.")



# A) Publications over time (line)
if not papers_per_year.empty:
    plt.figure(figsize=(10, 5))
    papers_per_year.plot(kind="line", marker="o")
    plt.title("Number of Publications per Year")
    plt.xlabel("Year")
    plt.ylabel("Number of Papers")
    plt.tight_layout()
    outpath = os.path.join(FIG_DIR, "publications_over_time.png")
    plt.savefig(outpath, dpi=150)
    plt.close()
    print(f"Saved: {outpath}")
else:
    print("Skipping publications over time plot (no year data).")

# B) Bar chart: top journals
if not top_journals.empty:
    plt.figure(figsize=(10, 6))
    top_journals.plot(kind="bar")
    plt.title("Top Publishing Journals (top 20)")
    plt.xlabel("Journal")
    plt.ylabel("Number of Papers")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    outpath = os.path.join(FIG_DIR, "top_journals.png")
    plt.savefig(outpath, dpi=150)
    plt.close()
    print(f"Saved: {outpath}")
else:
    print("Skipping top journals bar chart (no journal column).")

# C) Word cloud of paper titles (if wordcloud available)
if title_freq:
    try:
        from wordcloud import WordCloud

        wc = WordCloud(width=1000, height=500, background_color="white")
        # generate from frequencies
        wc.generate_from_frequencies(dict(title_freq))
        outpath = os.path.join(FIG_DIR, "wordcloud_titles.png")
        wc.to_file(outpath)
        print(f"Saved: {outpath}")
    except Exception as e:
        print("WordCloud not generated (install `wordcloud` via pip). Error:", e)
        # fallback: save top words to text file
        with open(os.path.join(FIG_DIR, "top_title_words.txt"), "w", encoding="utf-8") as fh:
            for w, c in title_freq.most_common(200):
                fh.write(f"{w}\t{c}\n")
        print("Saved fallback top words file.")

# D) Distribution of paper counts by source (attempt multiple column names)
source_candidates = ["source_x", "source", "paper_source", "publisher", journal_col]
source_col = next((c for c in source_candidates if c and c in df.columns), None)
if source_col:
    plt.figure(figsize=(10, 6))
    df[source_col].value_counts().head(20).plot(kind="bar")
    plt.title(f"Top 20 values in '{source_col}'")
    plt.xlabel(source_col)
    plt.ylabel("Number of Papers")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    outpath = os.path.join(FIG_DIR, "source_distribution.png")
    plt.savefig(outpath, dpi=150)
    plt.close()
    print(f"Saved: {outpath}")
else:
    print("Skipping source distribution plot (no source-like column).")

print("\nDone. Figures saved in the 'figures/' folder where this script runs.")

