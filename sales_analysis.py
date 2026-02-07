import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# ===============================
# 1. Load Data
# ===============================
df = pd.read_csv("data/sales_data.csv")
print("\nRaw Data:")
print(df)

# ===============================
# 2. Data Cleaning
# ===============================
df["quantity"] = df["quantity"].fillna(1)
df["order_date"] = pd.to_datetime(df["order_date"])

# Feature engineering
df["total_sales"] = df["price"] * df["quantity"]

print("\nCleaned Data:")
print(df)

# Save cleaned data
os.makedirs("output", exist_ok=True)
df.to_csv("output/cleaned_data.csv", index=False)

# ===============================
# 3. KPI Calculations
# ===============================
total_revenue = df["total_sales"].sum()
total_orders = df["order_id"].nunique()
avg_order_value = total_revenue / total_orders

print("\nKPIs")
print("Total Revenue:", total_revenue)
print("Total Orders:", total_orders)
print("Average Order Value:", avg_order_value)

# ===============================
# 4. Product Performance
# ===============================
product_sales = (
    df.groupby("product")["total_sales"]
    .sum()
    .reset_index()
)

# ===============================
# 5. Monthly Sales Trend
# ===============================
df["month"] = df["order_date"].dt.strftime("%Y-%m")
monthly_sales = (
    df.groupby("month")["total_sales"]
    .sum()
    .reset_index()
)

# ===============================
# 6. Save Summary Report
# ===============================
summary = pd.DataFrame({
    "Metric": ["Total Revenue", "Total Orders", "Average Order Value"],
    "Value": [total_revenue, total_orders, avg_order_value]
})
summary.to_csv("output/summary_report.csv", index=False)

# ===============================
# 7. Visualization
# ===============================
plt.figure()
sns.barplot(x="product", y="total_sales", data=product_sales)
plt.title("Product-wise Sales")
plt.show()

plt.figure()
sns.lineplot(x="month", y="total_sales", data=monthly_sales, marker="o")
plt.title("Monthly Sales Trend")
plt.show()
