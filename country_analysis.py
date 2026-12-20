
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# ==========================================
# 1. PROJECT PATHS
# ==========================================

BASE_DIR = Path(__file__).resolve().parent

DATA_PATH = BASE_DIR / "data" / "netflix_cleaned.csv"
OUTPUT_DIR = BASE_DIR / "outputs"

OUTPUT_DIR.mkdir(exist_ok=True)

# ==========================================
# 2. LOAD DATASET
# ==========================================

df = pd.read_csv(DATA_PATH)

print("\n========== DATASET INFORMATION ==========")
print("Total Records:", len(df))
print("Total Columns:", len(df.columns))
print("Missing Country Values:", df["country"].isna().sum())

# ==========================================
# 3. EXTRACT AND CLEAN COUNTRY DATA
# ==========================================

country_data = df[["show_id", "title", "country"]].dropna(
    subset=["country"]
).copy()

country_data["country"] = country_data["country"].str.split(",")

country_data = country_data.explode("country")

country_data["country"] = country_data["country"].str.strip()

country_data = country_data[
    country_data["country"] != ""
]

# Avoid counting the same title-country association twice
country_data = country_data.drop_duplicates(
    subset=["show_id", "country"]
)

# ==========================================
# 4. COUNTRY-WISE CONTENT COUNT
# ==========================================

country_counts = (
    country_data["country"]
    .value_counts()
    .reset_index()
)

country_counts.columns = ["Country", "Content_Count"]

country_counts = country_counts.sort_values(
    by="Content_Count",
    ascending=False
).reset_index(drop=True)

country_counts.index += 1
country_counts.index.name = "Rank"

# ==========================================
# 5. TOP 10 COUNTRIES
# ==========================================

top_10 = country_counts.head(10).reset_index()

print("\n========== TOP 10 COUNTRIES ==========")
print(top_10.to_string(index=False))

# ==========================================
# 6. VISUALIZATION
# ==========================================

sns.set_theme(style="whitegrid")

plt.figure(figsize=(12, 7))

ax = sns.barplot(
    data=top_10,
    x="Content_Count",
    y="Country",
    hue="Country",
    palette="viridis",
    legend=False
)

plt.title(
    "Top 10 Countries by Netflix Content",
    fontsize=17,
    fontweight="bold",
    pad=18
)

plt.xlabel("Number of Titles", fontsize=12)
plt.ylabel("Country", fontsize=12)

for container in ax.containers:
    ax.bar_label(container, padding=5, fontsize=10)

plt.tight_layout()

plt.savefig(
    OUTPUT_DIR / "top_10_countries.png",
    dpi=300,
    bbox_inches="tight"
)

plt.close()

# ==========================================
# 7. SAVE COUNTRY RANKING REPORT
# ==========================================

country_counts.to_csv(
    OUTPUT_DIR / "country_ranking.csv",
    index=True
)

# ==========================================
# 8. BUSINESS INSIGHTS
# ==========================================

total_countries = country_counts.shape[0]
total_associations = len(country_data)

top_country = country_counts.iloc[0]["Country"]
top_country_count = int(
    country_counts.iloc[0]["Content_Count"]
)

top_5 = country_counts.head(5)

findings = f"""
NETFLIX COUNTRY-WISE CONTENT ANALYSIS
=====================================

DATASET OVERVIEW
----------------
Total Netflix Titles: {len(df)}
Missing Country Records: {df["country"].isna().sum()}
Unique Countries: {total_countries}
Total Title-Country Associations: {total_associations}

TOP COUNTRY
-----------
Country: {top_country}
Associated Titles: {top_country_count}

TOP 5 COUNTRIES
---------------
{top_5.to_string(index=False)}

KEY INSIGHTS
------------
1. {top_country} has the highest number of
   Netflix titles associated with it.

2. The analysis covers {total_countries} unique countries.

3. Some titles are associated with multiple countries,
   so total country-title associations can exceed
   the number of Netflix titles.

4. {df["country"].isna().sum()} records have missing
   country information and were excluded from
   country-wise counting.

CONCLUSION
----------
The analysis highlights the countries most frequently
associated with Netflix content and provides a
country-wise ranking for further business analysis.

Note: Country counts represent title-country
associations in the dataset, not necessarily
independent production counts.
"""

with open(
    OUTPUT_DIR / "findings.txt",
    "w",
    encoding="utf-8"
) as file:
    file.write(findings)

# ==========================================
# 9. FINAL OUTPUT
# ==========================================

print("\n========== ANALYSIS SUMMARY ==========")
print("Unique Countries:", total_countries)
print("Total Title-Country Associations:", total_associations)
print("Top Country:", top_country)
print("Top Country Content Count:", top_country_count)

print("\n========== OUTPUT FILES GENERATED ==========")
print("1. top_10_countries.png")
print("2. country_ranking.csv")
print("3. findings.txt")

print("\nCountry-wise analysis completed successfully!")
