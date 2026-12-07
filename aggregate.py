# Author: Christopher Estevez
# ISM2411 - Lab 15
"""
1. Yes they could understand the key findings, the tables are easy to read.
2. The mean order size was $409.32, which was 182.3% higher than the median order size of $144.99, indicating that a few large orders made the distribution right-skewed.
3. Making sure my charts are built correct was the hardest part but I think I started getting the hang of it towards the end.
"""
# AI Disclosure: Used AI as an explainer in exercise 2 and 3 with various portions that I kept getting the same error over and over.
import pandas as pd

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])


# --- Exercise 1: Revenue by Region ---
# Business Question: Which region has the highest revenue?

by_region = df.groupby("region")["revenue"].sum().reset_index() # lookup the total revenue by region because we want to see which region has the highest revenue
by_region = by_region.sort_values("revenue"
                                  , ascending=False
)

print(by_region)

# charting the revenue by region

plt.figure(figsize=(10, 5))
plt.bar(by_region["region"]
        , by_region["revenue"]
        , color= "gold"
)
plt.title("Total Revenue by Region")
plt.xlabel("Region")
plt.ylabel("Revenue ($)")
plt.tight_layout()
plt.savefig("charts/q1_revenue_by_region.png"
            , dpi=150
)
plt.show() # show after savefig because savefig can sometimes cause issues with the display of the plot

top_region = by_region.iloc[0]["region"] # this is the region with the highest revenue, which is the first row of the sorted dataframe
top_revenue = by_region.iloc[0]["revenue"] # and this is the revenue for that region, which is also in the first row of the sorted dataframe

print(f"{top_region} was the top region with ${top_revenue:,.2f} in total revenue.")


# --- Exercise 2: Monthly Revenue Trend ---
# Business Question: Which month had the highest revenue, and how much higher was it than the average monthly revenue?
df["month"] = df["order_date"].dt.month # tells pandas to create a new column called "month" that extracts the month from the "order_date" column

monthly = df.groupby("month")["revenue"].sum().reset_index() # setts monthly to a new dataframe that groups the original dataframe by month and sums the revenue for each month, then resets the index so that month is a column instead of an index

print(monthly)

# charting the monthly revenue trend

plt.figure(figsize=(10, 5))
plt.plot(
    monthly["month"],
    monthly["revenue"],
    marker="o",
    linewidth=2,
    color="#60a5fa"
)
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue ($)")
plt.xticks(range(1, 13))
plt.tight_layout()
plt.savefig("charts/q2_monthly_trend.png"
            , dpi=150)
plt.show()

peak_month = monthly.loc[monthly["revenue"] # says to look in the monthly dataframe for the row where the revenue is equal to the maximum revenue, and then return the value in the "month" column for that row
                         .idxmax()
                         , "month"
]
peak_revenue = monthly["revenue"].max()
average_revenue = monthly["revenue"].mean()
percent_above_average = ((peak_revenue - average_revenue) / average_revenue) * 100

print(
    f"Month {peak_month} had the highest revenue at "
    f"${peak_revenue:,.2f}, which was "
    f"{percent_above_average:.1f}% above the monthly average."
)

# --- Exercise 3: Order Size Distribution ---
# Business Question: Are most orders small, or are there a few very large orders that skew the distribution?

import seaborn as sns

plt.figure(figsize=(8, 5))
sns.histplot(df["revenue"], bins=20, color="#34d399")
plt.title("Order Size Distribution")
plt.xlabel("Revenue per Order ($)")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.savefig("charts/q3_order_distribution.png", dpi=150)
plt.show()

median_order = df["revenue"].median()
mean_order = df["revenue"].mean()

print(f"Median order size: ${median_order:,.2f}")
print(f"Mean order size: ${mean_order:,.2f}")

if mean_order > median_order:
    print(
        "The distribution is right-skewed. The median is a better measure "
        "of a typical order because large orders pull the mean upward."
    )
elif mean_order < median_order:
    print(
        "The distribution is left-skewed. The median is a better measure "
        "of a typical order because small orders pull the mean downward."
    )
else:
    print(
        "The distribution is approximately symmetric because the mean "
        "and median are approximately equal."
    )


# --- Exercise 4: Custom Business Question ---
# Business question: Which product category generates the most revenue?
# A bar chart is appropriate because it compares separate categories.

category_revenue = (
    df.groupby("product_category")["revenue"]
    .sum()
    .reset_index()
    .sort_values("revenue", ascending=False)
)

print(category_revenue)

plt.figure(figsize=(10, 5))
plt.bar(
    category_revenue["product_category"],
    category_revenue["revenue"],
    color="#a78bfa"
)
plt.title("Total Revenue by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Revenue ($)")
plt.xticks(rotation=30, ha="right")
plt.tight_layout()
plt.savefig("charts/q4_custom.png", dpi=150)
plt.show()

highest_category_revenue = category_revenue["revenue"].max()

print("The highest category revenue was:")
print(f"${highest_category_revenue:,.2f}")

print("The category with the highest revenue was:")
print(
    category_revenue[
        category_revenue["revenue"] == highest_category_revenue
    ]
)


# --- Exercise 5: Seaborn Version ---

# Exercise 3 uses sns.histplot instead of plt.hist.
# Seaborn gives the histogram a cleaner appearance while using similar code.


# --- Exercise 6: Multiple Aggregations ---

by_region = df.groupby("region").agg({"revenue": "sum", "order_id": "count"}).reset_index()

print(by_region)

# Most orders: 3, West
# Highest average order value: 605454.95, South