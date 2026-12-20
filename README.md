# Netflix Country-Wise Content Analysis

A Python-based data analysis project that explores the country-wise distribution of Netflix titles. The project extracts individual country names, calculates content counts, ranks countries, and visualizes the top 10 countries associated with Netflix content.

## Project Overview

This project analyzes Netflix content data to understand how titles are distributed across different countries. Since a single title can be associated with multiple countries, the country information is cleaned and separated before performing the analysis.

The results are presented through a country-wise ranking report, data visualization, and business insights.

## Objectives

- Extract and clean country information from the dataset.
- Handle missing country values.
- Calculate the number of titles associated with each country.
- Identify and rank the top 10 countries.
- Generate visualizations to present the findings.
- Derive meaningful business insights from the analysis.

## Technologies Used

- Python
- Pandas
- Matplotlib
- Seaborn

## Project Structure

```text
Task_3_Country_Analysis/
│
├── data/
│   └── netflix_cleaned.csv
│
├── outputs/
│   ├── country_ranking.csv
│   ├── findings.txt
│   └── top_10_countries.png
│
├── notebooks/
│
├── country_analysis.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Dataset Overview

- Total Records: 8,790
- Total Columns: 10
- Missing Country Values: 287
- Unique Countries Identified: 85
- Total Title-Country Associations: 8,503

Missing country values were excluded from country-wise analysis. Multiple countries associated with a title were separated and counted individually.

## Top 10 Countries by Netflix Content

| Rank | Country | Content Count |
|---:|---|---:|
| 1 | United States | 3,240 |
| 2 | India | 1,057 |
| 3 | United Kingdom | 638 |
| 4 | Pakistan | 421 |
| 5 | Canada | 271 |
| 6 | Japan | 259 |
| 7 | South Korea | 214 |
| 8 | France | 213 |
| 9 | Spain | 182 |
| 10 | Mexico | 138 |

### Data Visualization

The following chart presents the top 10 countries based on their associated Netflix title counts.

![Top 10 Countries by Netflix Content](outputs/top_10_countries.png)

## Key Business Insights

1. The United States ranks first with 3,240 associated titles.
2. India ranks second with 1,057 associated titles.
3. The United Kingdom holds the third position with 638 titles.
4. The analysis identifies 85 unique countries.
5. Multiple countries can be associated with a single Netflix title, so country-title associations may exceed the total number of titles.
6. Country information was missing for 287 records, which were excluded from the country-wise counting process.

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/ishitamehra-create/Auspify_Netflix_Country_Analysis
```

### 2. Navigate to the Project Folder

```bash
cd Task_3_Country_Analysis
```

### 3. Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

### 4. Run the Analysis

```bash
python country_analysis.py
```

## Output Files

- `top_10_countries.png` – Visualization of the top 10 countries.
- `country_ranking.csv` – Complete country-wise content ranking.
- `findings.txt` – Summary of analysis and business insights.

## Conclusion

The analysis provides an overview of Netflix titles associated with different countries. By cleaning and extracting country information, the project identifies the leading countries and presents the findings through rankings and visualizations.

This project demonstrates practical applications of data cleaning, data aggregation, GroupBy operations, and data visualization using Python.

---

**Internship Project:** Data Analysis Using Python  
**Organization:** Auspify Technologies