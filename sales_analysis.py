import pandas as pd
import matplotlib.pyplot as plt

# Sales Dataset
data = {
    "Product": ["Laptop", "Mobile", "Tablet", "Laptop",
                "Mobile", "Tablet", "Laptop", "Mobile"],
    "Quantity": [2, 5, 3, 1, 4, 2, 3, 6],
    "Price": [50000, 20000, 15000, 50000,
              20000, 15000, 50000, 20000]
}

df = pd.DataFrame(data)

# Calculate Revenue
df["Revenue"] = df["Quantity"] * df["Price"]

print("===== SALES DATA =====")
print(df)

# Total Revenue
total_revenue = df["Revenue"].sum()

# Product-wise Sales
product_sales = df.groupby("Product")["Revenue"].sum()

# Best Selling Product
best_product = product_sales.idxmax()

print("\n===== SALES REPORT =====")
print("Total Revenue:", total_revenue)
print("\nProduct-wise Revenue:")
print(product_sales)
print("\nTop Revenue Product:", best_product)

# Create Chart
product_sales.plot(kind="bar", title="Product-wise Sales")

plt.xlabel("Product")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("sales_chart.png")
plt.show()

# Save Analysis
df.to_csv("sales_analysis_report.csv", index=False)

print("\nProject completed successfully!")
