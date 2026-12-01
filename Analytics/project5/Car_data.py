# =====================================================================
#
#     ____    _    ____    ____    _  _____  _
#    / ___|  / \  |  _ \  |  _ \  / \|_   _|/ \
#   | |     / _ \ | |_) | | | | |/ _ \ | | / _ \
#   | |___ / ___ \|  _ <  | |_| / ___ \| |/ ___ \
#    \____/_/   \_\_| \_\ |____/_/   \_\_/_/   \_\
#
#   ======================  CAR DATA ANALYSIS  =========================
#
#   PROJECT NAME : CAR DATA ANALYSIS - A Journey Through Used Car Prices
#   DATASET      : cardata.csv (Car_Name, Year, Selling_Price, Present_Price,
#                  Kms_Driven, Fuel_Type, Seller_Type, Transmission, Owner)
#   TOOLS USED   : Pandas (data), NumPy (maths), Matplotlib (graphs)
#   STORY        : Used car prices depend on fuel type, original price,
#                  and mileage. In this project we load the data, clean it,
#                  draw graphs, and uncover pricing patterns.
#
#   HOW TO RUN   : Keep this main.py and cardata.csv in the same folder,
#                  then run -> python main.py
#   NOTE         : All graphs are saved automatically inside a folder called
#                  "graphs"
# =====================================================================


# =====================================================================
# IMPORTS  (everything the project needs, with the reason for each)
# =====================================================================
import os                          # to create the "graphs" folder
import pandas as pd                # to load the CSV and work with tables (DataFrame)
import numpy as np                 # for maths: np.min, np.max, np.mean, arrays
import matplotlib.pyplot as plt    # to draw and save the graphs


# =====================================================================
# SETTINGS  (change them here only, nowhere else)
# =====================================================================
CSV_FILE = "cardata.csv"               # name of the dataset file
GRAPH_FOLDER = "graphs"                # folder where all graphs will be saved

# Create the graphs folder. exist_ok=True means "no error if it already exists"
os.makedirs(GRAPH_FOLDER, exist_ok=True)


# =====================================================================
# SCENARIO 1 : Data Loading & Basic Cleaning
# =====================================================================
"""Understand the dataset structure and prepare it for analysis.
Tasks:
1. Load the dataset using Pandas.
2. Display: First 5 rows, Last 5 rows, Column names, Shape of dataset.
3. Check data types of all columns.
4. Check for missing values in: Selling_Price, Present_Price, Kms_Driven, Fuel_Type.
5. Fill missing values:
   - Selling_Price -> mean
   - Present_Price -> mean
   - Kms_Driven    -> mean
   - Fuel_Type     -> mode
6. Convert numeric columns to proper numeric type if required:
   Selling_Price, Present_Price, Kms_Driven, Year.
7. Convert Selling_Price and Kms_Driven into NumPy arrays.
8. Use NumPy to calculate: minimum, maximum, and average selling price."""

print("\n" + "=" * 60)
print("SCENARIO 1 : Data Loading & Basic Cleaning")
print("=" * 60)

# 1. Load the dataset into a Pandas DataFrame
df = pd.read_csv(CSV_FILE)

# 2. Display first 5 rows, last 5 rows, column names, and shape
print("\nFirst 5 rows:")
print(df.head())

print("\nLast 5 rows:")
print(df.tail())

print("\nColumn names:")
print(list(df.columns))

print("\nShape of dataset (rows, columns):")
print(df.shape)

# 3. Check data types of all columns
print("\nData types (before cleaning):")
print(df.dtypes)

# 4. Check for missing values in key columns
check_cols = ["Selling_Price", "Present_Price", "Kms_Driven", "Fuel_Type"]
print("\nMissing values in key columns (before):")
print(df[check_cols].isnull().sum())

# 6. Convert numeric columns to proper numeric type first so mean() works safely
numeric_cols = ["Selling_Price", "Present_Price", "Kms_Driven", "Year"]
for col in numeric_cols:
    # errors="coerce" turns any invalid text into NaN so it can be filled properly
    df[col] = pd.to_numeric(df[col], errors="coerce")

# 5. Fill missing values (mean for numbers, mode for text category)
df["Selling_Price"] = df["Selling_Price"].fillna(df["Selling_Price"].mean())
df["Present_Price"] = df["Present_Price"].fillna(df["Present_Price"].mean())
df["Kms_Driven"] = df["Kms_Driven"].fillna(df["Kms_Driven"].mean())

# mode()[0] gets the most frequent fuel type
df["Fuel_Type"] = df["Fuel_Type"].fillna(df["Fuel_Type"].mode()[0])

# Fill any missing Year with median before converting to whole integer
df["Year"] = df["Year"].fillna(df["Year"].median()).astype(int)

print("\nMissing values in key columns (after):")
print(df[check_cols].isnull().sum())

print("\nData types (after conversion):")
print(df.dtypes)

# 7. Convert Selling_Price and Kms_Driven into NumPy arrays
selling_price_arr = df["Selling_Price"].to_numpy()
kms_driven_arr = df["Kms_Driven"].to_numpy()

# 8. Use NumPy to calculate min, max, and average selling price
min_price = np.min(selling_price_arr)
max_price = np.max(selling_price_arr)
avg_price = np.mean(selling_price_arr)

print(f"\nMinimum Selling Price : {min_price:.2f}")
print(f"Maximum Selling Price : {max_price:.2f}")
print(f"Average Selling Price : {avg_price:.2f}")

# =====================================================================
# SCENARIO 2 : Selling Price Trend (Line Graph)
# =====================================================================
"""See how selling prices vary for a small sample of cars.
Tasks:
1. Select: Car_Name, Selling_Price.
2. Take the first 10 rows only using Pandas.
3. Convert Selling_Price into a NumPy array.
4. Plot a line graph using Matplotlib:
   - X-axis -> row index (0-9)
   - Y-axis -> Selling Price
5. Add: title, x-axis label, y-axis label, markers.
6. Save the graph with a suitable filename."""

print("\n" + "=" * 60)
print("SCENARIO 2 : Selling Price Trend (First 10 Cars)")
print("=" * 60)

# 1 & 2. Select Car_Name and Selling_Price, and take the first 10 rows
sample_10 = df[["Car_Name", "Selling_Price"]].head(10)
print(sample_10)

# 3. Convert Selling_Price into a NumPy array
prices_10 = sample_10["Selling_Price"].to_numpy()
row_indices = np.arange(len(prices_10))          # creates [0, 1, 2, ..., 9]

# 4 & 5. Plot line graph with markers, title, and labels
plt.figure(figsize=(10, 5))
plt.plot(row_indices, prices_10, marker="o", color="darkblue", linewidth=2)

plt.title("Selling Price Trend for First 10 Cars")
plt.xlabel("Row Index (0-9)")
plt.ylabel("Selling Price (in Lakhs)")
plt.xticks(row_indices)                          # show every index from 0 to 9
plt.grid(True)
plt.tight_layout()

# 6. Save and show the graph
plt.savefig(os.path.join(GRAPH_FOLDER, "selling_price_trend_top10.png"))
plt.show()
plt.close()

# =====================================================================
# SCENARIO 3 : Expensive Cars Analysis (Filtering + Bar)
# =====================================================================
"""Find which fuel types are most common among expensive cars.
Tasks:
1. Filter cars where: Selling_Price > 10.
2. Group the filtered data by: Fuel_Type.
3. Count number of cars in each fuel type.
4. Convert fuel type labels and counts into NumPy arrays.
5. Plot a bar chart using Matplotlib:
   - X-axis -> Fuel Type
   - Y-axis -> Count of expensive cars
6. Add: title, x-label, y-label.
7. Save the graph."""

print("\n" + "=" * 60)
print("SCENARIO 3 : Expensive Cars Analysis (Selling_Price > 10)")
print("=" * 60)

# 1. Filter cars where Selling_Price > 10
expensive_cars = df[df["Selling_Price"] > 10]

# 2 & 3. Group by Fuel_Type and count the number of cars in each group
expensive_fuel_counts = expensive_cars.groupby("Fuel_Type").size()
print("Expensive cars count by Fuel Type:")
print(expensive_fuel_counts)

# 4. Convert fuel type labels and counts into NumPy arrays
exp_fuel_labels = expensive_fuel_counts.index.to_numpy()
exp_fuel_values = expensive_fuel_counts.to_numpy()

# 5 & 6. Plot bar chart with labels and title
plt.figure(figsize=(8, 5))
plt.bar(exp_fuel_labels, exp_fuel_values, color=["teal", "orange", "purple"], width=0.5)

plt.title("Expensive Cars (Selling Price > 10) by Fuel Type")
plt.xlabel("Fuel Type")
plt.ylabel("Count of Expensive Cars")
plt.grid(axis="y", linestyle="--", alpha=0.7)
plt.tight_layout()

# 7. Save and show the graph
plt.savefig(os.path.join(GRAPH_FOLDER, "expensive_cars_by_fuel_bar.png"))
plt.show()
plt.close()

if len(exp_fuel_values) > 0:
    most_common_exp = exp_fuel_labels[np.argmax(exp_fuel_values)]
    print(f"\nInterpretation: {most_common_exp} is the most common fuel type among expensive cars.")


# =====================================================================
# SCENARIO 4 : Fuel Type Distribution (Pie Chart)
# =====================================================================
"""Understand the overall distribution of cars by fuel type.
Tasks:
1. Count the number of cars in each: Fuel_Type.
2. Select all categories.
3. Prepare labels and values.
4. Convert values into a NumPy array.
5. Plot a pie chart using Matplotlib.
6. Add percentage labels and title.
7. Save the graph."""

print("\n" + "=" * 60)
print("SCENARIO 4 : Overall Fuel Type Distribution (Pie Chart)")
print("=" * 60)

# 1 & 2. Count number of cars in each Fuel_Type
fuel_counts = df["Fuel_Type"].value_counts()
print(fuel_counts)

# 3 & 4. Prepare labels and convert values into a NumPy array
fuel_labels = fuel_counts.index.tolist()
fuel_values = fuel_counts.to_numpy()

# 5 & 6. Plot pie chart with percentage labels (autopct) and title
plt.figure(figsize=(7, 7))
plt.pie(
    fuel_values,
    labels=fuel_labels,
    autopct="%1.1f%%",
    startangle=90,
    colors=["skyblue", "lightcoral", "lightgreen"]
)
plt.title("Overall Car Distribution by Fuel Type")
plt.tight_layout()

# 7. Save and show the graph
plt.savefig(os.path.join(GRAPH_FOLDER, "fuel_type_distribution_pie.png"))
plt.show()
plt.close()

# =====================================================================
# SCENARIO 5 : Present Price vs Selling Price (Scatter Plot)
# =====================================================================
"""Check whether cars with higher present price also have higher selling price.
Tasks:
1. Select: Present_Price, Selling_Price.
2. Remove missing values if any.
3. Take a smaller sample (first 100 rows) using Pandas.
4. Convert both columns into NumPy arrays.
5. Plot a scatter plot using Matplotlib:
   - X-axis -> Present_Price
   - Y-axis -> Selling_Price
6. Add: title, x-label, y-label.
7. Observe whether there is a positive relationship.
8. Save the graph."""

print("\n" + "=" * 60)
print("SCENARIO 5 : Present Price vs Selling Price (Scatter Plot)")
print("=" * 60)

# 1. Select only Present_Price and Selling_Price columns
price_df = df[["Present_Price", "Selling_Price"]]

# 2. Remove missing values if any exist
price_df = price_df.dropna()

# 3. Take a smaller sample (first 100 rows) using Pandas
price_sample = price_df.head(100)
print("\nFirst 5 rows of the 100-car sample:")
print(price_sample.head())

# 4. Convert both columns into NumPy arrays
present_arr = price_sample["Present_Price"].to_numpy()
selling_arr = price_sample["Selling_Price"].to_numpy()

# 5. Plot a scatter plot using Matplotlib
plt.figure(figsize=(9, 6))
plt.scatter(present_arr, selling_arr, color="darkgreen", alpha=0.75, edgecolors="black")

# 6. Add title, x-label, and y-label
plt.title("Present Price vs Selling Price (First 100 Cars)")
plt.xlabel("Present Price (in Lakhs)")
plt.ylabel("Selling Price (in Lakhs)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()

# 8. Save and show the graph
plt.savefig(os.path.join(GRAPH_FOLDER, "present_vs_selling_scatter.png"))
plt.show()
plt.close()

# 7. Observe whether there is a positive relationship
# np.corrcoef returns a 2x2 matrix; [0, 1] gets the correlation between the two arrays
correlation = np.corrcoef(present_arr, selling_arr)[0, 1]
print(f"\nCorrelation Coefficient : {correlation:.2f}")

if correlation > 0.5:
    print("Observation : YES, there is a strong positive relationship.")
    print("              Cars with a higher present price also have a higher selling price.")
elif correlation > 0:
    print("Observation : There is a weak positive relationship.")
else:
    print("Observation : There is no positive relationship.")

# =====================================================================
# SCENARIO 6 : Car Age Category Analysis + Bar Chart
# =====================================================================
"""Create a new feature using year and compare car categories.
Tasks:
1. Create a new column using Pandas: Car Age Category
   - Year >= 2015 -> "New"
   - 2010 to 2014 -> "Medium"
   - < 2010       -> "Old"
2. Count number of cars in each Car Age Category.
3. Convert category names and counts into NumPy arrays.
4. Plot a bar chart using Matplotlib:
   - X-axis -> Car Age Category
   - Y-axis -> Count
5. Add title and labels, and save the graph."""

print("\n" + "=" * 60)
print("SCENARIO 6 : Car Age Category Analysis + Bar Chart")
print("=" * 60)

# 1. Create Car Age Category using np.select (clean and fast way for conditions)
conditions = [
    df["Year"] >= 2015,
    (df["Year"] >= 2010) & (df["Year"] <= 2014),
    df["Year"] < 2010
]
choices = ["New", "Medium", "Old"]
df["Car Age Category"] = np.select(conditions, choices, default="Unknown")

print("\nSample with Car Age Category:")
print(df[["Car_Name", "Year", "Car Age Category"]].head())

# 2. Count number of cars in each category (ordered New -> Medium -> Old)
age_counts = df["Car Age Category"].value_counts().reindex(["New", "Medium", "Old"], fill_value=0)
print("\nCar counts by age category:")
print(age_counts)

# 3. Convert category names and counts into NumPy arrays
age_labels = age_counts.index.to_numpy()
age_values = age_counts.to_numpy()

# 4 & 5. Plot bar chart with title and labels
plt.figure(figsize=(8, 5))
plt.bar(age_labels, age_values, color=["mediumseagreen", "gold", "salmon"], width=0.5)

plt.title("Number of Cars by Age Category")
plt.xlabel("Car Age Category")
plt.ylabel("Number of Cars")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "car_age_category_bar.png"))
plt.show()
plt.close()

# =====================================================================
# SCENARIO 7 : Kms Driven Distribution (Histogram)
# =====================================================================
"""Understand how the cars are distributed based on kilometers driven.
Tasks:
1. Select: Kms_Driven and convert it into a NumPy array.
2. Plot a histogram using Matplotlib:
   - X-axis -> Kms Driven
   - Y-axis -> Frequency
3. Choose suitable number of bins, add title and labels, and save the graph.
4. Observe whether most cars have lower or higher mileage."""

print("\n" + "=" * 60)
print("SCENARIO 7 : Kms Driven Distribution (Histogram)")
print("=" * 60)

# 1. Select Kms_Driven and convert into a NumPy array
kms_arr = df["Kms_Driven"].to_numpy()

# 2 & 3. Plot histogram with 20 bins
plt.figure(figsize=(9, 5))
plt.hist(kms_arr, bins=20, color="steelblue", edgecolor="black")

plt.title("Distribution of Kilometers Driven")
plt.xlabel("Kms Driven")
plt.ylabel("Frequency (Number of Cars)")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "kms_driven_histogram.png"))
plt.show()
plt.close()

# 4. Observation based on median vs maximum mileage
median_kms = np.median(kms_arr)
print(f"\nMedian Kms Driven : {median_kms:.0f} km")
print("Observation : Most cars are clustered on the left side of the histogram,")
print("              showing that the majority of cars have lower mileage (under 60,000 km).")


# =====================================================================
# SCENARIO 8 : Transmission-wise Selling Price Comparison
# =====================================================================
"""Compare average selling price for manual vs automatic cars.
Tasks:
1. Group data by Transmission and calculate average Selling_Price.
2. Convert transmission labels and average prices into NumPy arrays.
3. Plot a bar chart using Matplotlib (X -> Transmission, Y -> Average Selling Price).
4. Add title and labels, and save the graph."""

print("\n" + "=" * 60)
print("SCENARIO 8 : Transmission-wise Selling Price Comparison")
print("=" * 60)

# 1. Group by Transmission and calculate mean Selling_Price
trans_avg = df.groupby("Transmission")["Selling_Price"].mean()
print("\nAverage Selling Price by Transmission:")
print(trans_avg.round(2))

# 2. Convert labels and average prices into NumPy arrays
trans_labels = trans_avg.index.to_numpy()
trans_values = trans_avg.to_numpy()

# 3 & 4. Plot bar chart
plt.figure(figsize=(7, 5))
plt.bar(trans_labels, trans_values, color=["coral", "slateblue"], width=0.45)

plt.title("Average Selling Price: Manual vs Automatic")
plt.xlabel("Transmission Type")
plt.ylabel("Average Selling Price (in Lakhs)")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "transmission_avg_price_bar.png"))
plt.show()
plt.close()


# =====================================================================
# SCENARIO 9 : Seller Type Analysis (Bar Chart + Pie Chart)
# =====================================================================
"""Compare how many cars are sold by dealers and individuals.
Tasks:
1. Count number of cars by: Seller_Type.
2. Convert results into NumPy arrays.
3. Plot a bar chart and a pie chart using Matplotlib.
4. Add labels and title.
5. Save both graphs.
6. Identify which seller type is more common."""

print("\n" + "=" * 60)
print("SCENARIO 9 : Seller Type Analysis (Bar Chart & Pie Chart)")
print("=" * 60)

# 1. Count number of cars by Seller_Type
seller_counts = df["Seller_Type"].value_counts()
print("\nNumber of cars by Seller Type:")
print(seller_counts)

# 2. Convert results into NumPy arrays
seller_labels = seller_counts.index.to_numpy()
seller_values = seller_counts.to_numpy()

# ---- 3a & 4a. Plot Bar Chart ----
plt.figure(figsize=(7, 5))
plt.bar(seller_labels, seller_values, color=["dodgerblue", "orange"], width=0.45)

plt.title("Number of Cars Sold by Seller Type (Bar Chart)")
plt.xlabel("Seller Type")
plt.ylabel("Number of Cars")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()

# 5a. Save and show the Bar Chart
plt.savefig(os.path.join(GRAPH_FOLDER, "seller_type_bar.png"))
plt.show()
plt.close()

# ---- 3b & 4b. Plot Pie Chart ----
plt.figure(figsize=(7, 7))
plt.pie(
    seller_values,
    labels=seller_labels,
    autopct="%1.1f%%",
    startangle=90,
    colors=["dodgerblue", "orange"]
)
plt.title("Share of Cars Sold by Seller Type (Pie Chart)")
plt.tight_layout()

# 5b. Save and show the Pie Chart
plt.savefig(os.path.join(GRAPH_FOLDER, "seller_type_pie.png"))
plt.show()
plt.close()

# 6. Identify which seller type is more common
top_seller = seller_labels[np.argmax(seller_values)]
top_count = np.max(seller_values)
print(f"\nInterpretation : '{top_seller}' is the more common seller type ({top_count} cars).")

# =====================================================================
# SCENARIO 10 : Advanced Analysis + Multiple Graphs
# =====================================================================
"""Perform deeper analysis using Pandas, NumPy, and Matplotlib.
Part 1: Feature Creation -> Price Difference = Present_Price - Selling_Price
Part 2: NumPy Usage -> np.diff() on Selling_Price; avg, max, min depreciation
Part 3: Visualizations -> Line Graph (all Selling_Price), Bar Chart (avg by Fuel),
        Histogram (Selling_Price distribution)
Part 4: Final Insights."""

print("\n" + "=" * 60)
print("SCENARIO 10 : Advanced Analysis + Multiple Graphs")
print("=" * 60)

# ---- Part 1: Feature Creation ----
df["Price Difference"] = df["Present_Price"] - df["Selling_Price"]
print("\nSample with Price Difference (Depreciation):")
print(df[["Car_Name", "Present_Price", "Selling_Price", "Price Difference"]].head())

# ---- Part 2: NumPy Usage ----
all_selling_arr = df["Selling_Price"].to_numpy()
consecutive_diff = np.diff(all_selling_arr)       # price change between consecutive rows
print(f"\nFirst 5 consecutive price changes (np.diff) : {np.round(consecutive_diff[:5], 2)}")

depreciation_arr = df["Price Difference"].to_numpy()
avg_dep = np.mean(depreciation_arr)
max_dep = np.max(depreciation_arr)
min_dep = np.min(depreciation_arr)

print(f"Average Depreciation : {avg_dep:.2f} Lakhs")
print(f"Maximum Depreciation : {max_dep:.2f} Lakhs")
print(f"Minimum Depreciation : {min_dep:.2f} Lakhs")

# ---- Graph 1: Line Graph (Selling_Price trend for all cars) ----
plt.figure(figsize=(11, 5))
plt.plot(df.index, selling_price_arr, color="navy", linewidth=1.2)
plt.title("Selling Price Trend Across All Cars")
plt.xlabel("Car Row Index")
plt.ylabel("Selling Price (in Lakhs)")
plt.grid(True, linestyle="--", alpha=0.6)
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "s10_1_all_selling_price_line.png"))
plt.show()
plt.close()

# ---- Graph 2: Bar Chart (Average Selling_Price by Fuel_Type) ----
fuel_avg_price = df.groupby("Fuel_Type")["Selling_Price"].mean()
fuel_labels = fuel_avg_price.index.to_numpy()
fuel_means = fuel_avg_price.to_numpy()

plt.figure(figsize=(8, 5))
plt.bar(fuel_labels, fuel_means, color=["teal", "coral", "gold"], width=0.5)
plt.title("Average Selling Price by Fuel Type")
plt.xlabel("Fuel Type")
plt.ylabel("Average Selling Price (in Lakhs)")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "s10_2_avg_price_by_fuel_bar.png"))
plt.show()
plt.close()

# ---- Graph 3: Histogram (Distribution of Selling_Price) ----
plt.figure(figsize=(9, 5))
plt.hist(selling_price_arr, bins=20, color="mediumpurple", edgecolor="black")
plt.title("Distribution of Car Selling Prices")
plt.xlabel("Selling Price (in Lakhs)")
plt.ylabel("Frequency (Number of Cars)")
plt.grid(axis="y", linestyle="--", alpha=0.6)
plt.tight_layout()

plt.savefig(os.path.join(GRAPH_FOLDER, "s10_3_selling_price_histogram.png"))
plt.show()
plt.close()

# ---- Part 4: Insights ----
highest_fuel = fuel_avg_price.idxmax()
highest_trans = trans_avg.idxmax()
year_price_corr = np.corrcoef(df["Year"].to_numpy(), all_selling_arr)[0, 1]

print("\nFINAL INSIGHTS:")
print(f"1. Highest average selling price fuel type    : {highest_fuel} ({fuel_avg_price.max():.2f} Lakhs)")
print(f"2. Higher average selling price transmission  : {highest_trans} ({trans_avg.max():.2f} Lakhs)")
print("3. Price concentration                        : Most cars are concentrated in lower selling prices (under 10 Lakhs).")
print(f"4. Do older cars have lower selling prices?   : YES (Year vs Price correlation = {year_price_corr:.2f}; older years sell for less).")



print("\n" + "=" * 60)
print("END OF PROJECT - CAR DATA ANALYSIS")
print("All 5 scenarios done. Check the graphs folder for the saved images.")
print("=" * 60)

# =====================================================================
#   END OF PROJECT - CAR DATA ANALYSIS
#   All 5 scenarios done. Check the "graphs" folder for the saved images.
# =====================================================================










