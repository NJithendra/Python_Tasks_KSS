# ====================================================================================
# PROJECT NAME : SCOTTISH HILLS - A Data Journey Across the Highlands
# DATASET      : scottish_hills.csv  (Hill Name, Height, Latitude, Longitude, Osgrid)
# TOOLS USED   : Pandas (data), NumPy (maths), Matplotlib (graphs)
# STORY: Scotland has 282 mountains over 900 metres. In this project we
#        load the data, clean it, group the hills into regions, draw graphs
#        and finally answer three questions:
#        "Which region has the tallest hills? Which height category is
#         the most common? What is the distribution pattern of heights?"
#
#                 /\            /\/\
#            /\  /  \    /\    /    \  /\
#           /  \/    \  /  \  /      \/  \
#   ~~~~~~~/          \/    \/            \~~~~~~~
#
# HOW TO RUN : keep this main.py and the CSV file in the same folder, then
#              python main.py
# NOTE       : All graphs are saved automatically inside a folder called
#              "graphs"
# ======================================================================================


# =====================================================================
# IMPORTS  (everything the project needs, with the reason for each)
# =====================================================================
import os                          # to create the "graphs" folder
import pandas as pd                # to load the CSV and work with tables (DataFrame)
import numpy as np                 # for maths: np.diff, np.where, np.median
import matplotlib.pyplot as plt    # to draw and save the graphs


# =====================================================================
# SETTINGS  (change them here only, nowhere else)
# =====================================================================
CSV_FILE = "scottish_hills.csv"        # name of the dataset file
GRAPH_FOLDER = "graphs"                # folder where all graphs will be saved

# Create the graphs folder. exist_ok=True means "no error if it already exists"
os.makedirs(GRAPH_FOLDER, exist_ok=True)


# =====================================================================
# SCENARIO 1 : Data Loading & Basic Cleaning
# =====================================================================
"""Tasks:
1. Load the dataset using Pandas.
2. Display: first 5 rows and column names.
3. Check for missing values in: Height, Region.
4. Fill missing values: Height -> use mean, Region -> use mode.
5. Convert Height column to numeric if required."""
# =====================================================================

print("\n" + "=" * 60)
print("SCENARIO 1 : Data Loading & Basic Cleaning")
print("=" * 60)

# 1. Load the dataset using Pandas
df = pd.read_csv(
    r"C:\Users\narah\OneDrive\Desktop\task\Analytics\Project3\scottish_hills.csv"
)

# 2. Display the first 5 rows and the column names
print("\nColumn names in the CSV file:")
print(list(df.columns))

# The CSV has NO "Region" column, but the tasks use one, so we create it from
# the location of every hill. Latitude splits North / South and Longitude splits
# East / West. We split at the MEDIAN, so half of the hills fall on each side.
lat_middle = df["Latitude"].median()
lon_middle = df["Longitude"].median()

north_or_south = np.where(df["Latitude"] >= lat_middle, "North", "South")
east_or_west = np.where(df["Longitude"] >= lon_middle, "East", "West")
df["Region"] = north_or_south + "-" + east_or_west      # e.g. "North-West"

print("\nFirst 5 rows:")
print(df.head())                       # head() shows the first 5 rows by default

print("\nColumn names (after adding Region):")
print(list(df.columns))

# 3. Check for missing values in Height and Region
print("\nMissing values (before):")
print(df[["Height", "Region"]].isnull().sum())    # isnull().sum() counts empty cells

# 5. Convert Height to numeric if required
# errors="coerce" turns anything that is not a number into NaN
df["Height"] = pd.to_numeric(df["Height"], errors="coerce")

# 4. Fill missing values
# Height is a number -> MEAN, Region is text -> MODE (most frequent value)
df["Height"] = df["Height"].fillna(df["Height"].mean())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])

print("\nMissing values After Cleaning:")
print(df.isnull().sum())
print("\nData type of Height:", df["Height"].dtype)


# =====================================================================
# SCENARIO 2 : Line Graph + Save
# =====================================================================
"""You want to see how heights vary.
Tasks:
1. Select: Hill Name, Height.
2. Take first 10 rows only.
3. Convert Height into a NumPy array.
4. Plot a line graph: X-axis -> index (0-9), Y-axis -> Height.
5. Add title and labels.
6. Save the graph: plt.savefig("hill_heights_line.png")"""
# ======================================================================

print("\n" + "=" * 60)
print("SCENARIO 2 : Height of the First 10 Hills (Line Graph)")
print("=" * 60)

# 1 & 2. Select Hill Name and Height, then keep only the first 10 rows
first_ten = df[["Hill Name", "Height"]].head(10)
print(first_ten)

# 3. Convert Height into a NumPy array
heights_ten = first_ten["Height"].to_numpy()
print("\nNumPy array:", heights_ten)

# 4 & 5. Line graph: X = index 0-9, Y = Height, with title and labels
plt.figure(figsize=(8, 5))
plt.plot(np.arange(len(heights_ten)), heights_ten, marker="o", color="darkblue")
plt.title("Height Variation of First 10 Hills")
plt.xlabel("Index (0-9)")
plt.ylabel("Height (m)")
plt.grid(True)
plt.tight_layout()

# 6. Save the graph
plt.savefig(os.path.join(GRAPH_FOLDER, "hill_heights_line.png"))
plt.show()
plt.close()

highest_i = heights_ten.argmax()          # argmax gives the position of the biggest value
lowest_i = heights_ten.argmin()
print(f"\nHighest of the 10: {first_ten['Hill Name'].iloc[highest_i]} ({heights_ten[highest_i]} m)")
print(f"Lowest of the 10 : {first_ten['Hill Name'].iloc[lowest_i]} ({heights_ten[lowest_i]} m)")


# =====================================================================
# SCENARIO 3 : Filtering + Bar Chart + Save
# =====================================================================
"""You want to analyze tall hills.
Tasks:
1. Filter hills where Height > 900.
2. Count number of hills per Region.
3. Select top regions.
4. Convert results to NumPy arrays.
5. Plot a bar chart: X-axis -> Region, Y-axis -> count.
6. Rotate labels for clarity.
7. Save graph: plt.savefig("tall_hills_bar.png")"""
# ======================================================================

print("\n" + "=" * 60)
print("SCENARIO 3 : Tall Hills (> 900 m) per Region (Bar Chart)")
print("=" * 60)

# 1. Filter: keep only hills taller than 900 m
tall_hills = df[df["Height"] > 900]
print("Hills in the dataset      :", len(df))
print("Hills taller than 900 m   :", len(tall_hills))
print("(The smallest hill is", df["Height"].min(), "m, so every hill passes the filter.)")

# 2 & 3. Count hills per Region and select the top regions
# value_counts() sorts from biggest to smallest, head(4) keeps the top 4 regions
top_regions = tall_hills["Region"].value_counts().head(4)
print("\nTall hills per Region:")
print(top_regions)

# 4. Convert the results to NumPy arrays
region_names = top_regions.index.to_numpy()
region_counts = top_regions.to_numpy()
print("\nNumPy arrays:")
print(region_names)
print(region_counts)

# 5 & 6. Bar chart with rotated labels
plt.figure(figsize=(8, 5))
plt.bar(region_names, region_counts, color="tab:blue")
plt.title("Number of Tall Hills (>900m) per Region")
plt.xlabel("Region")
plt.ylabel("Count")
plt.xticks(rotation=45)                 # rotate so the names do not overlap
plt.tight_layout()

# 7. Save the graph
plt.savefig(os.path.join(GRAPH_FOLDER, "tall_hills_bar.png"))
plt.show()
plt.close()


# =====================================================================
# SCENARIO 4 : Pie Chart (Region Distribution) + Save
# =====================================================================
"""You want to see the distribution of hills.
Tasks:
1. Count the number of hills per Region.
2. Select top 5 regions.
3. Prepare labels and values.
4. Plot a pie chart.
5. Add percentage labels.
6. Save graph: plt.savefig("region_distribution.png")"""
# =====================================================================
print("\n" + "=" * 60)
print("SCENARIO 4 : Distribution of Hills by Region (Pie Chart)")
print("=" * 60)

# 1 & 2. Count hills per Region and keep the top 5 (there are only 4 regions)
region_share = df["Region"].value_counts().head(5)
print(region_share)

# 3. Prepare labels (region names) and values (counts)
pie_labels = region_share.index.to_numpy()
pie_values = region_share.to_numpy()

# 4 & 5. Pie chart with percentage labels
# autopct="%.1f%%" writes the percentage with one decimal on every slice
plt.figure(figsize=(7, 7))
plt.pie(pie_values, labels=pie_labels, autopct="%.1f%%", startangle=90)
plt.title("Distribution of Hills by Region")

# 6. Save the graph
plt.savefig(os.path.join(GRAPH_FOLDER, "region_distribution.png"))
plt.show()
plt.close()

biggest = pie_labels[0]
print(f"\nInterpretation: {biggest} has the most hills "
      f"({pie_values[0] / pie_values.sum() * 100:.1f}%).")


# =====================================================================
# SCENARIO 5 : Advanced Analysis + Multiple Graphs
# =====================================================================
"""You want deeper insights.
Part 1: Feature Creation
1. New column Height Category: Height >= 1000 -> "Very High",
   800-999 -> "High", < 800 -> "Moderate"
Part 2: NumPy Usage
2. Convert Height to a NumPy array and calculate differences with np.diff()
Part 3: Visualizations
4. Line graph: height trend for all hills
5. Stacked bar chart: count of Height Category per Region
6. Histogram: distribution of Height
Part 4: Save all graphs
Part 5: Insights - tallest region, most common category, distribution pattern"""
# ======================================================================
print("\n" + "=" * 60)
print("SCENARIO 5 : Advanced Analysis + Multiple Graphs")
print("=" * 60)

# ---- Part 1: Height Category ----
# np.where works like an IF-ELSE for a whole column at once.
# The inner np.where handles "High" / "Moderate", the outer one picks "Very High".
df["Height_Category"] = np.where(df["Height"] >= 1000, "Very High",
                                 np.where(df["Height"] >= 800, "High", "Moderate"))

print("\nHeight category counts:")
print(df["Height_Category"].value_counts())
print("\n(No hill is below 800 m, so the 'Moderate' category stays empty.)")

# ---- Part 2: Height differences using np.diff ----
# np.diff gives (next value - current value), so 282 hills give 281 differences.
heights = df["Height"].to_numpy()
differences = np.diff(heights)

print("\nFirst 10 height differences:", np.round(differences[:10], 1))
print("Biggest rise between two neighbours :", round(differences.max(), 1), "m")
print("Biggest fall between two neighbours :", round(differences.min(), 1), "m")
print("Average absolute change             :", round(np.abs(differences).mean(), 1), "m")

# ---- Part 3a: Line graph of height trend for all hills ----
plt.figure(figsize=(9, 5))
plt.plot(np.arange(len(heights)), heights, color="tab:blue")
plt.title("Height Trend of All Hills")
plt.xlabel("Index")
plt.ylabel("Height (m)")
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "height_trend.png"))
plt.show()
plt.close()

# ---- Part 3b: Stacked bar chart of Height Category per Region ----
# groupby(...).size() counts rows, unstack() turns the categories into columns
category_counts = df.groupby(["Region", "Height_Category"]).size().unstack(fill_value=0)
categories = [c for c in ["High", "Very High"] if c in category_counts.columns]

plt.figure(figsize=(8, 6))
bottom_values = np.zeros(len(category_counts))           # where the next layer should start
for cat, color in zip(categories, ["tab:blue", "tab:orange"]):
    plt.bar(category_counts.index, category_counts[cat],
            bottom=bottom_values, label=cat, color=color)
    bottom_values = bottom_values + category_counts[cat].values   # next layer sits on top

plt.title("Height Category Distribution per Region")
plt.xlabel("Region")
plt.ylabel("Count")
plt.legend(title="Height_Category")
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "height_category_stacked.png"))
plt.show()
plt.close()

print("\nCount of Height Category per Region:")
print(category_counts)

# ---- Part 3c: Histogram of Height ----
plt.figure(figsize=(8, 5))
plt.hist(heights, bins=10, color="tab:blue", edgecolor="black")
plt.title("Height Distribution")
plt.xlabel("Height (m)")
plt.ylabel("Frequency")
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "height_histogram.png"))
plt.show()
plt.close()

# ---- Part 5: Insights ----
print("\n" + "-" * 60)
print("INSIGHTS")
print("-" * 60)

# 5a. Which region has the tallest hills?
avg_by_region = df.groupby("Region")["Height"].mean().sort_values(ascending=False)
max_by_region = df.groupby("Region")["Height"].max()
tallest_hill = df.loc[df["Height"].idxmax()]

print("\n1) Which region has the tallest hills?")
print("   Average height per region:")
print(avg_by_region.round(1).to_string())
print(f"   Tallest region (average height): {avg_by_region.index[0]}")
print(f"   Region of the single tallest hill: {tallest_hill['Region']} "
      f"({tallest_hill['Hill Name']}, {tallest_hill['Height']} m)")

# 5b. Which category is the most common?
common = df["Height_Category"].value_counts()
print("\n2) Which category is the most common?")
print(f"   Most common Height Category: {common.index[0]} ({common.iloc[0]} hills, "
      f"{common.iloc[0] / len(df) * 100:.1f}%)")

# 5c. Distribution pattern of heights
mean_h, median_h = heights.mean(), np.median(heights)
skew = df["Height"].skew()                     # skew > 0 means a long tail on the right
print("\n3) Distribution pattern of heights:")
print(f"   Mean = {mean_h:.1f} m, Median = {median_h:.1f} m, Std = {heights.std():.1f} m")
print(f"   Range = {heights.min()} m to {heights.max()} m, Skewness = {skew:.2f}")
share_below_1100 = (heights < 1100).mean() * 100
print(f"   {share_below_1100:.1f}% of the hills are below 1100 m")
if skew > 0.5 and mean_h > median_h:
    print("   Pattern: RIGHT-SKEWED - many hills just under/over 1000 m and only a few very tall ones.")

# =====================================================================
#   END OF PROJECT - SCOTTISH HILLS
#   All 5 scenarios done. Check the "graphs" folder for the saved images.
# =====================================================================

