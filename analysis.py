import pandas as pd
import matplotlib.pyplot as plt
import random

# 1. GENERATE REALISTIC RAW DATA (Simulating a messy export)
random.seed(42)
regions = ["North", "South", "East", "West"]
categories = ["Electronics", "Apparel", "Home & Kitchen", "Groceries"]

raw_data = []
for i in range(1, 201):
    order_id = f"ORD-{1000 + i}"
    region = random.choice(regions)
    category = random.choice(categories)
    units = random.randint(1, 15)
    unit_price = random.choice([250, 500, 1200, 3500, 8000])
    # Introduce realistic dirty data (~5% missing prices, some negative units)
    if i % 20 == 0:
        unit_price = None
    if i % 35 == 0:
        units = -2
    raw_data.append([order_id, region, category, units, unit_price])

# Add 5 duplicate rows to test deduplication
raw_data.extend(raw_data[:5])

df = pd.DataFrame(raw_data, columns=["Order_ID", "Region", "Category", "Units", "Unit_Price"])
print(f"Raw dataset shape: {df.shape}")

# 2. DATA CLEANING
# Remove duplicate orders
df = df.drop_duplicates(subset=["Order_ID"]).copy()

# Fix invalid negative unit entries
df["Units"] = df["Units"].abs()

# Fill missing prices using the median price of that specific product category
df["Unit_Price"] = df["Unit_Price"].fillna(
    df.groupby("Category")["Unit_Price"].transform("median")
)

# Feature Engineering: Create a Total Revenue column
df["Revenue"] = df["Units"] * df["Unit_Price"]
print(f"Cleaned dataset shape: {df.shape}\n")

# 3. EXPLORATORY DATA ANALYSIS (KPIs)
total_revenue = df["Revenue"].sum()
avg_order_value = df["Revenue"].mean()

category_summary = (
    df.groupby("Category")
    .agg(
        Total_Orders=("Order_ID", "count"),
        Total_Units=("Units", "sum"),
        Total_Revenue=("Revenue", "sum"),
    )
    .sort_values(by="Total_Revenue", ascending=False)
)

region_summary = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)

print(f"Total Revenue: INR {total_revenue:,.2f}")
print(f"Average Order Value (AOV): INR {avg_order_value:,.2f}\n")
print("--- Revenue by Category ---")
print(category_summary)
print("\n--- Revenue by Region ---")
print(region_summary)

# 4. EXPORT CLEAN DATA & VISUALIZATION
df.to_csv("cleaned_sales_data.csv", index=False)

plt.figure(figsize=(8, 5))
category_summary["Total_Revenue"].plot(kind="bar", color="#2b5c8f", edgecolor="black")
plt.title("Total Revenue by Product Category")
plt.xlabel("Category")
plt.ylabel("Revenue (INR)")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("revenue_by_category.png", dpi=150)
print("\nSaved 'cleaned_sales_data.csv' and 'revenue_by_category.png' successfully.")