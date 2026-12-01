
# IGN GAME REVIEWS DATA ANALYSIS

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# SCENARIO 1: DATA LOADING AND PREPROCESSING

df = pd.read_csv(r"C:\Users\narah\Downloads\ign.csv")
print("FIRST 5 ROWS")
print(df.head())
print("\nLAST 5 ROWS")
print(df.tail())
print("\nDATASET SHAPE")
print(df.shape)

# Remove unnecessary column
df.drop(columns=["Unnamed: 0"], inplace=True)

# Check missing values
print("\nMISSING VALUES")
print(df[["score", "genre", "platform"]].isnull().sum())

# Handle missing values
df["score"] = df["score"].fillna(df["score"].mean())
df["genre"] = df["genre"].fillna(df["genre"].mode()[0])

# Convert data types
df["score"] = df["score"].astype(float)

for col in ["release_year", "release_month", "release_day"]:
    df[col] = df[col].astype(int)

print("\nUPDATED DATA TYPES")
print(df.dtypes)
print("\nPREPROCESSED DATA")
print(df.head())

# SCENARIO 2: LINE GRAPH - SCORE TREND

yearly_scores = df.groupby("release_year")["score"].mean()

years = yearly_scores.index.to_numpy()
avg_scores = yearly_scores.values

plt.figure(figsize=(12, 6))

plt.plot(years, avg_scores, marker="o")

plt.title("Average Game Score Over Years")
plt.xlabel("Release Year")
plt.ylabel("Average Score")

plt.grid(True)
plt.tight_layout()

plt.savefig("avg_score_trend.png")
plt.show()
plt.close()

# SCENARIO 3: FILTERING AND BAR CHART

high_rated = df[df["score"] > 7]

platform_counts = high_rated["platform"].value_counts().head(10)

platforms = platform_counts.index.to_numpy()
counts = platform_counts.values

plt.figure(figsize=(12, 6))

plt.bar(platforms, counts)

plt.title("Top 10 Platforms with High-Rated Games")
plt.xlabel("Platform")
plt.ylabel("Number of Games")

plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("top_platforms_bar.png")
plt.show()
plt.close()

# SCENARIO 4: AGGREGATION AND PIE CHART

genre_counts = df["genre"].value_counts().head(5)

labels = genre_counts.index.to_numpy()
values = genre_counts.values

plt.figure(figsize=(9, 7))

plt.pie(
    values,
    labels=labels,
    autopct="%1.1f%%",
    startangle=90
)

plt.title("Top 5 Game Genres Distribution")

plt.tight_layout()
plt.savefig("genre_distribution.png")
plt.show()
plt.close()

# SCENARIO 5: ADVANCED ANALYSIS

# PART 1: FEATURE ENGINEERING

df["score_category"] = np.where(
    df["score"] >= 9, "Excellent",
    np.where(df["score"] >= 7, "Good", "Average")
)

df["editors_choice_num"] = df["editors_choice"].map({
    "Y": 1,
    "N": 0
})

print("\nSCORE CATEGORY COUNTS")
print(df["score_category"].value_counts())

print("\nEDITOR'S CHOICE COUNTS")
print(df["editors_choice_num"].value_counts())


# PART 2: NUMPY ANALYSIS

yearly_avg = df.groupby("release_year")["score"].mean().sort_index()

year_array = yearly_avg.index.to_numpy()
score_array = yearly_avg.values

yearly_growth = np.diff(score_array)

print("\nYEARLY SCORE GROWTH")
for i in range(len(yearly_growth)):
    print(year_array[i], "to", year_array[i+1], ":", yearly_growth[i])


# PART 3: VISUALIZATIONS

# LINE GRAPH - AVERAGE SCORE TREND

plt.figure(figsize=(12, 6))

plt.plot(year_array, score_array, marker="o")

plt.title("Average Score Trend")
plt.xlabel("Release Year")
plt.ylabel("Average Score")

plt.grid(True)
plt.tight_layout()

plt.savefig("score_trend.png")
plt.show()
plt.close()


# STACKED BAR CHART - SCORE CATEGORY

category_counts = pd.crosstab(
    df["release_year"],
    df["score_category"]
)

category_counts = category_counts.reindex(
    columns=["Average", "Good", "Excellent"],
    fill_value=0
)

category_counts.plot(
    kind="bar",
    stacked=True,
    figsize=(15, 7)
)

plt.title("Score Category per Release Year")
plt.xlabel("Release Year")
plt.ylabel("Number of Games")

plt.legend(title="Score Category")
plt.xticks(rotation=90)
plt.tight_layout()

plt.savefig("score_category_stacked.png")
plt.show()
plt.close()


# HISTOGRAM - SCORE DISTRIBUTION

plt.figure(figsize=(10, 6))

plt.hist(df["score"], bins=20, edgecolor="black")

plt.title("Game Score Distribution")
plt.xlabel("Score")
plt.ylabel("Frequency")

plt.tight_layout()

plt.savefig("score_distribution.png")
plt.show()
plt.close()

# PART 5: INSIGHTS

print("\n========== DATA ANALYSIS INSIGHTS ==========")

# Highest average score years
top_years = yearly_avg.sort_values(ascending=False).head(5)

print("\nYears with Highest Average Scores:")
print(top_years)

# High score trend
high_score_yearly = df[df["score"] >= 7].groupby(
    "release_year"
).size()

print("\nHigh-Rated Games Per Year:")
print(high_score_yearly)

# Editor's choice correlation
df["high_score"] = (df["score"] >= 7).astype(int)

correlation = df[
    ["editors_choice_num", "high_score"]
].corr().iloc[0, 1]

print("\nEditor's Choice and High Score Correlation:")
print(correlation)

print("\nAverage High-Score Rate by Editor's Choice:")
print(df.groupby("editors_choice")["high_score"].mean())

print("\nALL GRAPHS SAVED SUCCESSFULLY!")
