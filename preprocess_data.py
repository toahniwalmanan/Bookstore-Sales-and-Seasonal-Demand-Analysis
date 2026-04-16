import pandas as pd
import numpy as np

# 1. Load the dataset
df = pd.read_csv('Walmart.csv')

# 2. Handle missing values (if any)
# Checking for nulls
null_counts = df.isnull().sum()
print("Missing values per column before cleaning:\n", null_counts)

# 3. Rename columns to fit the "Bookstore" theme
# Since 'dept' doesn't exist, we focus on 'Store' -> 'Bookstore_ID'
df.rename(columns={
    'Store': 'Bookstore_ID',
    'Holiday_Flag': 'Is_Holiday'
}, inplace=True)

# 4. Convert Date to datetime
# The format in the CSV is DD-MM-YYYY
df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y', errors='coerce')

# 5. Feature Extraction
df['Year'] = df['Date'].dt.year
df['Month'] = df['Date'].dt.month
df['Quarter'] = df['Date'].dt.quarter
df['Week_of_Year'] = df['Date'].dt.isocalendar().week

# 6. Seasonal Mapping
def get_season(month):
    if month in [12, 1, 2]:
        return 'Winter'
    elif month in [3, 4, 5]:
        return 'Spring'
    elif month in [6, 7, 8]:
        return 'Summer'
    else:
        return 'Fall'

df['Season'] = df['Month'].apply(get_season)

# 7. Bookstore Specific Flags (Heuristic based on months)
# Summer Reading: June, July, August
df['Is_Summer_Reading'] = df['Month'].isin([6, 7, 8]).astype(int)
# Back to School: August, September
df['Is_Back_to_School'] = df['Month'].isin([8, 9]).astype(int)

# 8. Save the cleaned dataset
df.to_csv('Cleaned_Bookstore_Sales.csv', index=False)

# Display results
print("\nPreprocessing Complete!")
print("New Columns Added:", ['Year', 'Month', 'Quarter', 'Season', 'Is_Summer_Reading', 'Is_Back_to_School'])
print("\nFirst 5 rows of the cleaned data:")
print(df.head())
