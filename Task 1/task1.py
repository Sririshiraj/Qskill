import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df = pd.read_csv("superstore_data.csv")
df['Order_Date'] = pd.to_datetime(df['Order_Date'])
print("Dataset Info:\n", df.info())
print("\nFirst 5 rows:\n", df.head())
print("\nSummary Statistics:\n", df.describe())
avg_sales = df['Sales'].mean()
avg_profit = df['Profit'].mean()
print("\nAverage Sales:", avg_sales)
print("Average Profit:", avg_profit)

# Total Sales by Region
region_sales = df.groupby('Region')['Sales'].sum()

# Profit by Category
category_profit = df.groupby('Category')['Profit'].sum()

# -----------------------------------
# 🔷 Visualization 1: Bar Chart
# -----------------------------------
plt.figure()
region_sales.plot(kind='bar')
plt.title("Total Sales by Region")
plt.xlabel("Region")
plt.ylabel("Sales")
plt.show()

# -----------------------------------
# 🔷 Visualization 2: Scatter Plot
# -----------------------------------
plt.figure()
plt.scatter(df['Sales'], df['Profit'])
plt.title("Sales vs Profit")
plt.xlabel("Sales")
plt.ylabel("Profit")
plt.show()

# -----------------------------------
# 🔷 Visualization 3: Heatmap
# -----------------------------------
plt.figure()
corr = df[['Sales', 'Profit', 'Quantity', 'Discount']].corr()
sns.heatmap(corr, annot=True)
plt.title("Correlation Heatmap")
plt.show()

# -----------------------------------
# 🔷 Visualization 4: Category Profit
# -----------------------------------
plt.figure()
category_profit.plot(kind='bar')
plt.title("Profit by Category")
plt.xlabel("Category")
plt.ylabel("Profit")
plt.show()

# -----------------------------------
# 🔷 Time-Based Analysis
# -----------------------------------
monthly_sales = df.resample('M', on='Order_Date')['Sales'].sum()

plt.figure()
monthly_sales.plot()
plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")
plt.show()