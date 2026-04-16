import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the cleaned dataset
df = pd.read_csv('Cleaned_Bookstore_Sales.csv')
df['Date'] = pd.to_datetime(df['Date'])

# Set the style for plots
sns.set_theme(style="whitegrid")

# 2. Overall Sales Trend (Line Chart)
plt.figure(figsize=(12, 6))
monthly_sales = df.groupby('Date')['Weekly_Sales'].sum().reset_index()
sns.lineplot(data=monthly_sales, x='Date', y='Weekly_Sales', color='royalblue')
plt.title('Total Bookstore Sales Trend (2010-2012)', fontsize=15)
plt.xlabel('Date', fontsize=12)
plt.ylabel('Total Weekly Sales', fontsize=12)
plt.tight_layout()
plt.savefig('sales_trend.png')
plt.close()

# 3. Seasonal Sales Performance (Bar Chart)
plt.figure(figsize=(10, 6))
season_sales = df.groupby('Season')['Weekly_Sales'].mean().reindex(['Spring', 'Summer', 'Fall', 'Winter']).reset_index()
sns.barplot(data=season_sales, x='Season', y='Weekly_Sales', hue='Season', palette='viridis', legend=False)
plt.title('Average Weekly Sales by Season', fontsize=15)
plt.xlabel('Season', fontsize=12)
plt.ylabel('Average Weekly Sales', fontsize=12)
plt.tight_layout()
plt.savefig('seasonal_sales.png')
plt.close()

# 4. Top 10 Bookstore Branches (Bar Chart)
plt.figure(figsize=(10, 6))
top_branches = df.groupby('Bookstore_ID')['Weekly_Sales'].sum().sort_values(ascending=False).head(10).reset_index()
sns.barplot(data=top_branches, x='Bookstore_ID', y='Weekly_Sales', hue='Bookstore_ID', palette='magma', legend=False)
plt.title('Top 10 High-Performing Bookstore Branches', fontsize=15)
plt.xlabel('Bookstore ID', fontsize=12)
plt.ylabel('Total Sales', fontsize=12)
plt.tight_layout()
plt.savefig('branch_performance.png')
plt.close()

# 5. Correlation Heatmap (Economic Factors)
plt.figure(figsize=(10, 8))
cols_to_corr = ['Weekly_Sales', 'Temperature', 'Fuel_Price', 'CPI', 'Unemployment', 'Is_Holiday']
correlation = df[cols_to_corr].corr()
sns.heatmap(correlation, annot=True, cmap='coolwarm', fmt=".2f")
plt.title('Correlation: Sales vs Economic Factors', fontsize=15)
plt.tight_layout()
plt.savefig('correlation_heatmap.png')
plt.close()

print("\nEDA Complete!")
print("Visualizations saved: 'sales_trend.png', 'seasonal_sales.png', 'branch_performance.png', 'correlation_heatmap.png'")

# Summary Statistics for Insights
print("\n--- Sales Summary by Season ---")
print(df.groupby('Season')['Weekly_Sales'].describe()[['mean', 'std', 'max']])

print("\n--- Top 5 Best Selling Months ---")
monthly_avg = df.groupby('Month')['Weekly_Sales'].mean().sort_values(ascending=False)
print(monthly_avg.head(5))
