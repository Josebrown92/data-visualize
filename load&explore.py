# cord19_explore.py
import pandas as pd

# === 1. Load the dataset ===
# Adjust path if needed
file_path = "metadata.csv"

# Use low_memory=False to avoid dtype guessing issues
# Load everything as string first to prevent crashes on mixed types
df = pd.read_csv(file_path, low_memory=False, dtype=str)

print("\n=== Basic Info ===")
print(f"Rows: {df.shape[0]:,} | Columns: {df.shape[1]:,}")
print("\nFirst 3 rows:")
print(df.head(3))

# === 2. Column overview ===
print("\n=== Column Names (first 20) ===")
print(df.columns.tolist()[:20])

# === 3. Data types (forced to string, so let's inspect anyway) ===
print("\n=== Data Types ===")
print(df.dtypes.value_counts())

# === 4. Missing values in key columns ===
key_cols = ["title", "abstract", "doi", "publish_time", "journal", "authors"]
missing_summary = df[key_cols].isnull().mean().sort_values(ascending=False)
print("\n=== Missing Values in Key Columns (proportion) ===")
print(missing_summary)

# === 5. Duplicate checks ===
if "doi" in df.columns:
    dup_doi = df.duplicated("doi").sum()
    print(f"\nDuplicate DOIs: {dup_doi:,}")
if "sha" in df.columns:
    dup_sha = df.duplicated("sha").sum()
    print(f"Duplicate SHAs: {dup_sha:,}")

# === 6. Basic statistics ===
# publish_time can be parsed as datetime
if "publish_time" in df.columns:
    df["publish_time"] = pd.to_datetime(df["publish_time"], errors="coerce")
    print("\n=== Publish Time Stats ===")
    print(df["publish_time"].describe(datetime_is_numeric=True))

# Journal distribution
if "journal" in df.columns:
    print("\n=== Top 10 Journals ===")
    print(df["journal"].value_counts().head(10))

# Authors distribution
if "authors" in df.columns:
    print("\n=== Example Author Records ===")
    print(df["authors"].dropna().head(5))
