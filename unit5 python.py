# Retail Sales Insights Dashboard

# Step 1: Import Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set random seed
np.random.seed(42)

# Step 2: Generate Data using NumPy
daily_revenue = np.random.normal(5000, 1000, 30)
customers = np.random.poisson(100, 30)
revenue_per_customer = daily_revenue / customers

# Generate random store locations
locations = np.random.choice(['North', 'South', 'East', 'West'], 30)

# Step 3: Create DataFrame using Pandas
df = pd.DataFrame({
    'Day': range(1, 31),
    'Daily Revenue': daily_revenue,
    'Number of Customers': customers,
    'Revenue per Customer': revenue_per_customer,
    'Store Location': locations
})

# Display dataset
print("Retail Sales Dataset:")
print(df)

# Step 4: Statistical Analysis
print("\n--- Revenue Statistics ---")
print("Mean Revenue:", df['Daily Revenue'].mean())
print("Median Revenue:", df['Daily Revenue'].median())
print("Standard Deviation:", df['Daily Revenue'].std())

# Group by Store Location
location_revenue = df.groupby('Store Location')['Daily Revenue'].sum()

print("\n--- Total Revenue by Store Location ---")
print(location_revenue)

# Step 5: Matplotlib Visualization
fig, axes = plt.subplots(1, 2, figsize=(14, 5))

# Line Chart
axes[0].plot(df['Day'], df['Daily Revenue'], marker='o')
axes[0].set_title('Daily Revenue Over 30 Days')
axes[0].set_xlabel('Day')
axes[0].set_ylabel('Revenue (₹)')
axes[0].grid(True)

# Bar Chart
location_revenue.plot(kind='bar', ax=axes[1])
axes[1].set_title('Total Revenue by Store Location')
axes[1].set_xlabel('Store Location')
axes[1].set_ylabel('Revenue (₹)')

plt.tight_layout()
plt.show()

# Step 6: Seaborn Visualization
sns.set_theme(style="whitegrid")

# Scatter Plot with Regression Line
plt.figure(figsize=(8, 5))
sns.regplot(data=df, x='Number of Customers', y='Daily Revenue')
plt.title('Customers vs Daily Revenue')
plt.xlabel('Number of Customers')
plt.ylabel('Daily Revenue (₹)')
plt.show()

# Boxplot
plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x='Store Location', y='Revenue per Customer')
plt.title('Revenue per Customer by Store Location')
plt.xlabel('Store Location')
plt.ylabel('Revenue per Customer (₹)')
plt.show()

# Step 7: Conclusion
print("\n--- Conclusion ---")
print("The dataset was generated using NumPy and analyzed using Pandas.")
print("Matplotlib and Seaborn were used to visualize retail sales trends.")
print("The analysis helps understand daily revenue, customer patterns,")
print("and store location performance.")