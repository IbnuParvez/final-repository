import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from wordcloud import WordCloud

# Load data
def load_data(path="data/metadata.csv"):
    df = pd.read_csv(path)
    print("Shape:", df.shape)
    print(df.info())
    return df

# Clean data
def clean_data(df):
    df['publish_time'] = pd.to_datetime(df['publish_time'], errors="coerce")
    df['year'] = df['publish_time'].dt.year
    df['abstract_word_count'] = df['abstract'].fillna("").apply(lambda x: len(x.split()))
    return df

# Plot publications by year
def plot_publications_by_year(df):
    year_counts = df['year'].value_counts().sort_index()
    plt.figure(figsize=(8,4))
    sns.barplot(x=year_counts.index, y=year_counts.values, palette="Blues_d")
    plt.title("Publications by Year")
    plt.xlabel("Year")
    plt.ylabel("Number of Papers")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Plot top journals
def plot_top_journals(df, n=10):
    top_journals = df['journal'].value_counts().head(n)
    plt.figure(figsize=(8,4))
    sns.barplot(x=top_journals.values, y=top_journals.index, palette="viridis")
    plt.title(f"Top {n} Journals")
    plt.xlabel("Number of Papers")
    plt.tight_layout()
    plt.show()

# Word cloud for titles
def plot_wordcloud(df):
    text = " ".join(df['title'].dropna().astype(str))
    wc = WordCloud(width=800, height=400, background_color="white").generate(text)
    plt.figure(figsize=(10,5))
    plt.imshow(wc, interpolation="bilinear")
    plt.axis("off")
    plt.title("Word Cloud of Paper Titles")
    plt.show()
