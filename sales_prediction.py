import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# 1. Load the cleaned dataset
df = pd.read_csv('Cleaned_Bookstore_Sales.csv')
df['Date'] = pd.to_datetime(df['Date'])

# 2. Feature Selection & Preparation
# We convert categorical 'Season' to numbers (One-Hot Encoding)
df_model = pd.get_dummies(df, columns=['Season'], drop_first=True)

# Define features (X) and target (y)
# We exclude 'Date' as models don't handle raw dates well (we use Year/Month/Week instead)
features = [
    'Bookstore_ID', 'Is_Holiday', 'Temperature', 'Fuel_Price', 'CPI', 'Unemployment',
    'Year', 'Month', 'Quarter', 'Week_of_Year', 'Is_Summer_Reading', 'Is_Back_to_School',
    'Season_Spring', 'Season_Summer', 'Season_Winter'
]
X = df_model[features]
y = df_model['Weekly_Sales']

# 3. Train-Test Split (Chronological split is best for Time Series)
# We use 80% for training and 20% for testing
split_idx = int(len(df) * 0.8)
X_train, X_test = X[:split_idx], X[split_idx:]
y_train, y_test = y[:split_idx], y[split_idx:]

print(f"Training on {len(X_train)} samples, Testing on {len(X_test)} samples.")

# 4. Model 1: Linear Regression (Baseline)
lr_model = LinearRegression()
lr_model.fit(X_train, y_train)
lr_preds = lr_model.predict(X_test)

# 5. Model 2: Random Forest Regressor (Advanced)
rf_model = RandomForestRegressor(n_estimators=100, random_state=42)
rf_model.fit(X_train, y_train)
rf_preds = rf_model.predict(X_test)

# 6. Evaluation
def evaluate(name, true, pred):
    mae = mean_absolute_error(true, pred)
    r2 = r2_score(true, pred)
    print(f"\n--- {name} Metrics ---")
    print(f"Mean Absolute Error: ${mae:,.2f}")
    print(f"R-squared Score: {r2:.4f}")
    return r2

lr_r2 = evaluate("Linear Regression", y_test, lr_preds)
rf_r2 = evaluate("Random Forest Regressor", y_test, rf_preds)

# 7. Visualization: Actual vs Predicted (Random Forest)
plt.figure(figsize=(12, 6))
plt.scatter(y_test, rf_preds, alpha=0.5, color='teal')
plt.plot([y_test.min(), y_test.max()], [y_test.min(), y_test.max()], 'r--', lw=2)
plt.xlabel('Actual Sales ($)', fontsize=12)
plt.ylabel('Predicted Sales ($)', fontsize=12)
plt.title('Random Forest: Actual vs. Predicted Bookstore Sales', fontsize=15)
plt.tight_layout()
plt.savefig('actual_vs_predicted.png')
plt.close()

# 8. Feature Importance (Why is the model making these choices?)
plt.figure(figsize=(10, 6))
importances = pd.Series(rf_model.feature_importances_, index=features).sort_values(ascending=False)
sns.barplot(x=importances, y=importances.index, hue=importances.index, palette='viridis', legend=False)
plt.title('Feature Importance: What drives Bookstore Demand?', fontsize=15)
plt.tight_layout()
plt.savefig('feature_importance.png')
plt.close()

print("\nSales Prediction Complete!")
print("Visualizations saved: 'actual_vs_predicted.png', 'feature_importance.png'")
