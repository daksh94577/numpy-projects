import numpy as np
# Sales Data (3Products×12 Months)
sales = np.array([
    [200, 220, 250, 270, 300, 310, 330, 350, 370, 400, 420, 450],  # Product A
    [150, 160, 170, 180, 200, 210, 230, 240, 260, 280, 300, 320],  # Product B
    [100, 120, 130, 140, 150, 170, 180, 200, 210, 230, 250, 270]   # Product C
])

products = ["Product A", "Product B", "Product C"]
months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
          "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

print(" SALES DATA ANALYSIS \n")
#  Total Yearly Sales of Each Product
product_total = np.sum(sales, axis=1)

print("Yearly Sales of Each Product:")
for i in range(len(products)):
    print(f"{products[i]}: {product_total[i]}")
# 2. Monthly Total Sales (All Products)
monthly_total = np.sum(sales, axis=0)

print("\nMonthly Total Sales (All Products):")
for i in range(len(months)):
    print(f"{months[i]}: {monthly_total[i]}")
#  Best Performing Month
best_month_index = np.argmax(monthly_total)
print(f"\nBest Performing Month: {months[best_month_index]} "
      f"with Sales = {monthly_total[best_month_index]}")
# Highest Selling Product
top_product_index = np.argmax(product_total)
print(f"\nTop Selling Product: {products[top_product_index]} "
      f"with Sales = {product_total[top_product_index]}")
# 5. Monthly Growth (Absolute)
growth = np.diff(monthly_total)

print("\nMonthly Growth (Absolute Increase):")
for i in range(len(growth)):
    print(f"{months[i]} to {months[i+1]}: {growth[i]}")
#  Monthly Percentage Growth
percent_growth = (growth / monthly_total[:-1]) * 100

print("\nMonthly Percentage Growth:")
for i in range(len(percent_growth)):
    print(f"{months[i]} to {months[i+1]}: {percent_growth[i]:.2f}%")
# Overall Company Revenue
total_revenue = np.sum(sales)
print(f"\nTotal Company Revenue (Year): {total_revenue}")

print("\nANALYSIS COMPLETE")