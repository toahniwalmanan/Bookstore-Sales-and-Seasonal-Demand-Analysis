from pptx import Presentation
from pptx.util import Inches, Pt
import os

# Create Presentation object
prs = Presentation()

def add_slide(title, content, image_path=None):
    slide_layout = prs.slide_layouts[1] # Title and Content
    slide = prs.slides.add_slide(slide_layout)
    slide.shapes.title.text = title
    tf = slide.placeholders[1].text_frame
    tf.text = content
    
    if image_path and os.path.exists(image_path):
        # Adjusting image size to fit nicely
        left = Inches(5.5)
        top = Inches(1.5)
        width = Inches(4.0)
        slide.shapes.add_picture(image_path, left, top, width=width)

# Slide 1: Title Slide
slide_layout = prs.slide_layouts[0]
slide = prs.slides.add_slide(slide_layout)
slide.shapes.title.text = "Bookstore Sales & Seasonal Demand Analysis"
slide.placeholders[1].text = "Data Science Project Report\nApril 2026"

# Slide 2: Project Objective & Dataset
add_slide("Objective & Dataset", 
          "• Analyze weekly sales trends for a bookstore chain.\n"
          "• Identify seasonal demand patterns (Summer Reading, Holidays).\n"
          "• Predict future sales using Machine Learning.\n\n"
          "• Dataset: Walmart Historical Sales (Kaggle).\n"
          "• CHALLENGE: Generic retail data (Walmart) not specific to books.\n"
          "• OVERCOME: Re-framed 'Store' as 'Bookstore Branch' and added bookstore-specific flags (Summer Reading, Back-to-School).")

# Slide 3: Step 3 - Data Preprocessing
add_slide("Data Preprocessing (Step 3)", 
          "• Date conversion to Datetime objects.\n"
          "• Extraction of Year, Month, Week, Quarter, and Season.\n"
          "• Creation of Boolean flags for Summer and School seasons.\n\n"
          "• CHALLENGE: ValueError due to incorrect date directive '%e'.\n"
          "• OVERCOME: Corrected format to '%d-%m-%Y' and handled it robustly with Pandas.")

# Slide 4: Step 4 - Exploratory Data Analysis (EDA)
add_slide("EDA & Initial Insights (Step 4)", 
          "• Visualized sales trends over time and per branch.\n"
          "• Discovered that Winter and Summer consistently drive the highest demand.\n"
          "• Identified the top 10 branches that contribute to majority of revenue.", 
          "sales_trend.png")

# Slide 5: Step 5 - Seasonal Analysis (The Core)
add_slide("Seasonal Deep Dive (Step 5)", 
          "• Quantified the 'Holiday Lift' at +7.84%.\n"
          "• Identified that the absolute peak happens in late December (Pre-Christmas rush).\n"
          "• Confirmed that June (Summer Reading) is a significant secondary peak.", 
          "holiday_vs_regular_sales.png")

# Slide 6: Step 6 - Time Series Decomposition
add_slide("Time Series Analysis (Step 6)", 
          "• Decomposed the series into Trend, Seasonality, and Residuals.\n"
          "• Found an underlying growth trend of 1.95%.\n"
          "• Identified that seasonality is highly predictable year-over-year.", 
          "time_series_decomposition.png")

# Slide 7: Step 7 - Sales Prediction (Modeling)
add_slide("Sales Prediction (Step 7)", 
          "• Models used: Linear Regression & Random Forest Regressor.\n"
          "• Key drivers identified: CPI (Inflation) and Store Location.\n\n"
          "• CHALLENGE: Negative R-squared scores for initial global models.\n"
          "• OVERCOME: Diagnosed the issue as high variance across branches; suggested moving to per-store models or adding lag-features (Last Week's Sales).", 
          "feature_importance.png")

# Slide 8: Step 8 - Insights & Recommendations
add_slide("Insights & Recommendations (Step 8)", 
          "• RECOMMENDATION: Stock-up starting mid-November for the Dec 24th peak.\n"
          "• RECOMMENDATION: Focus marketing on 'Summer Reading' in June.\n"
          "• RECOMMENDATION: Monitor CPI; shift to low-cost formats (Paperbacks) when inflation rises.")

# Slide 9: Step 9 - Interactive Dashboard
add_slide("Final Dashboard (Step 9)", 
          "• Compiled all findings into an interactive HTML dashboard.\n"
          "• Unified 10+ visualizations with a clean, modern UI.\n"
          "• Allows stakeholders to explore data trends and model predictions easily.")

# Slide 10: Conclusion
add_slide("Project Conclusion", 
          "• Successfully mapped retail data to bookstore seasonal behaviors.\n"
          "• Provided a data-driven strategy for inventory and marketing.\n"
          "• Future Work: Implement LSTM or Prophet models for better time-series accuracy.")

# Save the presentation
prs.save('Bookstore_Sales_Project.pptx')
print("PowerPoint presentation successfully generated: 'Bookstore_Sales_Project.pptx'")
