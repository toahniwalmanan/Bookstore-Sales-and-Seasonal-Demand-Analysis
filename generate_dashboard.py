import os

# Define the dashboard title and description
title = "Bookstore Sales & Seasonal Demand Analysis"
subtitle = "Data-Driven Insights for Retail Optimization"

# List of visualizations and their descriptions
charts = [
    ("Sales Trend", "sales_trend.png", "Overall weekly sales trend from 2010 to 2012, showing periodic spikes during holiday seasons."),
    ("Seasonal Performance", "seasonal_sales.png", "Comparison of average weekly sales across the four seasons, highlighting Winter as the peak demand period."),
    ("Branch Performance", "branch_performance.png", "Identification of the top 10 high-performing bookstore branches by total sales volume."),
    ("Economic Correlation", "correlation_heatmap.png", "Heatmap showing the relationship between sales and external factors like CPI, Unemployment, and Temperature."),
    ("Holiday Impact", "holiday_vs_regular_sales.png", "A boxplot visualization quantifying the 'Holiday Lift' in sales compared to regular weeks."),
    ("Monthly Heatmap", "monthly_yearly_heatmap.png", "A breakdown of average sales by month and year, confirming December as the consistent annual peak."),
    ("Moving Averages", "moving_averages.png", "Smoothed sales data using 4-week and 12-week windows to identify broader market trends."),
    ("Time Series Decomposition", "time_series_decomposition.png", "Decomposing the data into Trend, Seasonality, and Residuals to understand underlying growth."),
    ("Model Prediction", "actual_vs_predicted.png", "Comparison of actual sales vs. predicted values from the Random Forest model."),
    ("Feature Importance", "feature_importance.png", "Analysis of which variables (e.g., Bookstore_ID, CPI, Month) most significantly influence sales.")
]

html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{title}</title>
    <style>
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f4f7f6;
            margin: 0;
            padding: 0;
            color: #333;
        }}
        header {{
            background-color: #2c3e50;
            color: white;
            padding: 40px 20px;
            text-align: center;
            box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        }}
        header h1 {{ margin: 0; font-size: 2.5em; }}
        header p {{ margin: 10px 0 0; font-size: 1.2em; opacity: 0.8; }}
        .container {{
            max-width: 1200px;
            margin: 40px auto;
            padding: 0 20px;
        }}
        .grid {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(500px, 1fr));
            gap: 30px;
        }}
        .card {{
            background: white;
            border-radius: 12px;
            overflow: hidden;
            box-shadow: 0 8px 16px rgba(0,0,0,0.08);
            transition: transform 0.3s ease;
        }}
        .card:hover {{
            transform: translateY(-5px);
        }}
        .card img {{
            width: 100%;
            height: auto;
            border-bottom: 1px solid #eee;
        }}
        .card-content {{
            padding: 20px;
        }}
        .card-content h3 {{
            margin: 0 0 10px;
            color: #2c3e50;
        }}
        .card-content p {{
            margin: 0;
            color: #666;
            font-size: 0.95em;
            line-height: 1.5;
        }}
        footer {{
            text-align: center;
            padding: 40px;
            color: #7f8c8d;
            font-size: 0.9em;
        }}
    </style>
</head>
<body>

<header>
    <h1>{title}</h1>
    <p>{subtitle}</p>
</header>

<div class="container">
    <div class="grid">
"""

for chart_title, filename, description in charts:
    if os.path.exists(filename):
        html_content += f"""
        <div class="card">
            <img src="{filename}" alt="{chart_title}">
            <div class="card-content">
                <h3>{chart_title}</h3>
                <p>{description}</p>
            </div>
        </div>
        """

html_content += """
    </div>
</div>

<footer>
    <p>Generated for Bookstore Sales Analysis Project &copy; 2026</p>
</footer>

</body>
</html>
"""

# Write the HTML file
with open('Dashboard.html', 'w') as f:
    f.write(html_content)

print("Dashboard successfully generated: 'Dashboard.html'")
print("You can now open 'Dashboard.html' in your browser to view the full report.")
