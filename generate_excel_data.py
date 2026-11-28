import pandas as pd
from datetime import datetime, timedelta

# Create 5 tables with referential integrity
products = pd.DataFrame({
    "ProductID": [101, 102, 103, 104, 105],
    "ProductName": ["Laptop Pro", "Wireless Mouse", "HD Monitor", "Mechanical Keyboard", "USB-C Hub"],
    "Category": ["Electronics", "Accessories", "Electronics", "Accessories", "Accessories"],
    "Unitprice": [75000, 1500, 18000, 4500, 2500]
})

customers = pd.DataFrame({
    "CustomerID": [1, 2, 3, 4],
    "CustomerName": ["Rahul Sharma", "Sneha Patel", "Amit Verma", "Priya Singh"],
    "Segment": ["Corporate", "Consumer", "Home Office", "Corporate"]
})

regions = pd.DataFrame({
    "RegionID": [10, 20, 30, 40],
    "RegionName": ["North", "South", "East", "West"],
    "Manager": ["Vikram Malhotra", "Ananya Iyer", "Rajesh Kumar", "Neha Gupta"]
})

dates = pd.DataFrame({
    "Date": [datetime(2026, 1, 1) + timedelta(days=i) for i in range(30)],
})
dates["Year"] = dates["Date"].dt.year
dates["Month"] = dates["Date"].dt.strftime("%B")
dates["Quarter"] = dates["Date"].dt.to_period("Q").astype(str)

sales = pd.DataFrame({
    "OrderID": [5001 + i for i in range(50)],
    "Date": [datetime(2026, 1, 1) + timedelta(days=(i * 3) % 30) for i in range(50)],
    "CustomerID": [1 + (i % 4) for i in range(50)],
    "ProductID": [101 + (i % 5) for i in range(50)],
    "RegionID": [10 + (10 * (i % 4)) for i in range(50)],
    "Quantity": [1 + (i % 3) for i in range(50)]
})
sales = sales.merge(products[["ProductID", "Unitprice"]], on="ProductID")
sales["TotalSales"] = sales["Quantity"] * sales["Unitprice"]
sales["TotalCost"] = sales["TotalSales"] * 0.75  # 25% profit margin estimated

# Save all 5 tables into an Excel workbook
with pd.ExcelWriter("sales_data_model.xlsx", engine="openpyxl") as writer:
    sales.to_excel(writer, sheet_name="Sales", index=False)
    products.to_excel(writer, sheet_name="Products", index=False)
    customers.to_excel(writer, sheet_name="Customers", index=False)
    regions.to_excel(writer, sheet_name="Regions", index=False)
    dates.to_excel(writer, sheet_name="Dates", index=False)

print("✅ Excel file 'sales_data_model.xlsx' with 5 tables generated successfully!")