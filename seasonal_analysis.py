import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Load the cleaned dataset
df = pd.read_csv('Cleaned_Bookstore_Sales.csv')
df['Date'] = pd.to_datetime(df['Date'])

sns.set_theme(style="whitegrid")

# 2. Holiday vs Non-Holiday Sales Comparison
plt.figure(figsize=(8, 6))
sns.boxplot(data=df, x='Is_Holiday', y='Weekly_Sales', hue='Is_Holiday', palette='Set2', legend=False)
plt.title('Holiday vs. Non-Holiday Weekly Sales', fontsize=15)
plt.xticks([0, 1], ['Regular Week', 'Holiday Week'])
plt.ylabel('Weekly Sales ($)', fontsize=12)
plt.tight_layout()
plt.savefig('holiday_vs_regular_sales.png')
plt.close()

# 3. Monthly Sales Distribution across Years (Consistency Check)
plt.figure(figsize=(12, 6))
# Pivot table for heatmap: Month vs Year
monthly_pivot = df.pivot_table(index='Month', columns='Year', values='Weekly_Sales', aggfunc='mean')
sns.heatmap(monthly_pivot, annot=True, fmt=".0f", cmap="YlGnBu")
plt.title('Average Weekly Sales: Month vs. Year Heatmap', fontsize=15)
plt.tight_layout()
plt.savefig('monthly_yearly_heatmap.png')
plt.close()

# 4. Identifying "Peak Weeks" (Top 10 highest sales weeks in history)
peak_weeks = df.sort_values(by='Weekly_Sales', ascending=False).head(10)
peak_weeks = peak_weeks[['Date', 'Weekly_Sales', 'Is_Holiday', 'Season']]

# 5. Calculating the "Holiday Lift"
avg_holiday = df[df['Is_Holiday'] == 1]['Weekly_Sales'].mean()
avg_regular = df[df['Is_Holiday'] == 0]['Weekly_Sales'].mean()
lift = ((avg_holiday - avg_regular) / avg_regular) * 100

print("\n--- Seasonal Analysis Results ---")
print(f"Average Holiday Sales: ${avg_holiday:,.2f}")
print(f"Average Regular Sales: ${avg_regular:,.2f}")
print(f"Holiday Sales Lift: {lift:.2f}%")

print("\n--- Top 10 Absolute Peak Sales Weeks ---")
print(peak_weeks)

# 6. Saving Monthly Trends for further analysis
monthly_trends = df.groupby('Month')['Weekly_Sales'].agg(['mean', 'median', 'std']).reset_index()
monthly_trends.to_csv('monthly_sales_trends.csv', index=False)

print("\nSeasonal Analysis Complete!")
print("Visualizations saved: 'holiday_vs_regular_sales.png', 'monthly_yearly_heatmap.png'")
