import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load dataset
df = pd.read_csv(r"C:\Users\Aditya\Downloads\Sample - Superstore.csv", encoding='latin-1')

print(df.head())
print(df.info())

# Convert date columns
df['Order Date'] = pd.to_datetime(df['Order Date'])
df['Ship Date'] = pd.to_datetime(df['Ship Date'])

# Extract year and month
df['Year'] = df['Order Date'].dt.year
df['Month'] = df['Order Date'].dt.month_name()

# Check for missing values
print(df.isnull().sum())

# Drop rows with nulls (if any)
df = df.dropna()

# Save cleaned data
df.to_csv(r"C:\Users\Aditya\Downloads\superstore_clean.csv", index=False)

# ----- Top 10 Products by Sales -----
top_products = df.groupby('Product Name')['Sales'].sum().sort_values(ascending=False).head(10)

plt.figure(figsize=(12,6))
sns.barplot(x=top_products.values, y=top_products.index, palette="viridis")
plt.title("Top 10 Products by Sales")
plt.xlabel("Total Sales")

# Add space so y-axis labels fit
plt.subplots_adjust(left=0.35)  # increase left margin
plt.tight_layout()

plt.show()


# ----- Monthly Sales Trend -----
monthly_sales = df.groupby(df['Order Date'].dt.to_period("M"))['Sales'].sum()

plt.figure(figsize=(12,6))
monthly_sales.plot(marker='o')
plt.title("Monthly Sales Trends")
plt.ylabel("Sales")
plt.xlabel("Month")
plt.grid(True)
plt.show()

# ----- Sales by Category -----
category_sales = df.groupby('Category')['Sales'].sum().sort_values(ascending=False)

plt.figure(figsize=(8,5))
sns.barplot(x=category_sales.index, y=category_sales.values, palette="coolwarm")
plt.title("Sales by Category")
plt.ylabel("Total Sales")
plt.show()

# ----- Sales by Region -----
region_sales = df.groupby('Region')['Sales'].sum().sort_values(ascending=False)

plt.figure(figsize=(8,5))
sns.barplot(x=region_sales.index, y=region_sales.values, palette="mako")
plt.title("Sales by Region")
plt.ylabel("Total Sales")
plt.show()

# ----- Discount vs Profit -----
plt.figure(figsize=(8,5))
sns.scatterplot(data=df, x='Discount', y='Profit', hue='Category', alpha=0.7)
plt.title("Discount vs Profit")
plt.show()
