# Name: Kasumi Thakur
# Roll Number: RU-25-10659
# Unit: 5
# Question: 5.1 - End-to-End Sales Data Cleaning & Aggregation

import pandas as pd

data = [
    ["O101", "2026-11-01", "North", "Electronics", "Mouse", 3, 500],
    ["O102", "2026-11-02", "South", "Stationery", "Notebook", 10, 50],
    ["O103", "2026-11-03", "East", "Electronics", "Keyboard", 2, 1200],
    ["O104", "2026-11-04", "West", "Furniture", "Chair", 1, 3500],
    ["O105", "2026-11-05", "North", "Stationery", "Pen", 20, 10],
    ["O106", "2026-11-06", "South", "Electronics", "Headphones", 2, 1800],
    ["O107", "2026-11-07", "East", "Furniture", "Desk", 1, 6000],
    ["O108", "2026-11-08", "West", "Stationery", "Notebook", None, 55],
    ["O109", "2026-11-09", "North", "Electronics", "USB Drive", 5, None],
    ["O110", "2026-11-10", "South", "Furniture", "Lamp", 2, 900],
    ["O111", "2026-11-11", "East", "Stationery", "Pen", 15, 12],
    ["O112", "2026-11-12", "West", "Electronics", "Monitor", 1, 9000],
    ["O113", "2026-11-13", "North", "Furniture", "Shelf", 2, 2200],
    ["O114", "2026-11-14", "South", "Stationery", "Folder", 8, 30],
    ["O115", "2026-11-15", "East", "Electronics", "Mouse", 4, 500],
    ["O101", "2026-11-01", "North", "Electronics", "Mouse", 3, 500],
    ["O102", "2026-11-02", "South", "Stationery", "Notebook", 10, 50]
]

columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]

def main():
    df = pd.DataFrame(data, columns=columns)
    print("--- ORIGINAL DATA ---")
    print(df.to_string(index=False))
    print("\nMissing values before cleaning:")
    print(df.isna().sum())

    df = df.drop_duplicates().copy()
    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

    print("\n--- CLEANED DATA ---")
    print(df.to_string(index=False))
    print("\nFilter using loc (North region):")
    print(df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
    print("\nFilter using iloc (first five rows):")
    print(df.iloc[:5])

    print("\n--- GROUPED BY REGION ---")
    print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- GROUPED BY CATEGORY ---")
    print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\n--- DESCRIPTIVE STATISTICS ---")
    print(df.describe(include="all"))

    df.to_csv("cleaned_sales.csv", index=False)
    print("\nSaved cleaned data to cleaned_sales.csv")

if __name__ == "__main__":
    main()
