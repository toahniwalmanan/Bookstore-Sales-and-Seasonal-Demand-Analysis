import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose

# 1. Load the cleaned dataset
df = pd.read_csv('Cleaned_Bookstore_Sales.csv')
df['Date'] = pd.to_datetime(df['Date'])

# 2. Prepare Time Series Data (Total Sales across all stores)
# We aggregate by date to get the "Chain-wide" performance
ts_data = df.groupby('Date')['Weekly_Sales'].sum().sort_index()

# 3. Moving Averages (Smoothing)
# 4-week (1 month) and 12-week (1 quarter) moving averages
ma_4 = ts_data.rolling(window=4).mean()
ma_12 = ts_data.rolling(window=12).mean()

plt.figure(figsize=(14, 7))
plt.plot(ts_data, label='Actual Weekly Sales', color='lightgray', alpha=0.7)
plt.plot(ma_4, label='4-Week Moving Avg (Monthly)', color='blue', linewidth=2)
plt.plot(ma_12, label='12-Week Moving Avg (Quarterly)', color='red', linewidth=2)
plt.title('Bookstore Sales: Moving Averages (Smoothing)', fontsize=15)
plt.legend()
plt.tight_layout()
plt.savefig('moving_averages.png')
plt.close()

# 4. Seasonal Decomposition
# Since the data is weekly, period=52 (52 weeks in a year)
decomposition = seasonal_decompose(ts_data, model='additive', period=52)

fig, (ax1, ax2, ax3, ax4) = plt.subplots(4, 1, figsize=(15, 12), sharex=True)
decomposition.observed.plot(ax=ax1, color='blue')
ax1.set_ylabel('Observed')
ax1.set_title('Time Series Decomposition: Trend, Seasonality, and Residuals', fontsize=15)

decomposition.trend.plot(ax=ax2, color='red')
ax2.set_ylabel('Trend')

decomposition.seasonal.plot(ax=ax3, color='green')
ax3.set_ylabel('Seasonality')

decomposition.resid.plot(ax=ax4, color='purple', style='o')
ax4.set_ylabel('Residuals')

plt.tight_layout()
plt.savefig('time_series_decomposition.png')
plt.close()

print("\nTime Series Analysis Complete!")
print("Visualizations saved: 'moving_averages.png', 'time_series_decomposition.png'")

# Check for overall trend direction
start_trend = decomposition.trend.dropna().iloc[0]
end_trend = decomposition.trend.dropna().iloc[-1]
trend_change = ((end_trend - start_trend) / start_trend) * 100

print(f"\n--- Trend Insight ---")
print(f"Initial Trend Level: ${start_trend:,.2f}")
print(f"Final Trend Level: ${end_trend:,.2f}")
print(f"Overall Trend Change: {trend_change:.2f}%")
