# Bike Sharing Demand Analysis

A Streamlit app that explores hourly bike rentals in Washington D.C. (2011-2012) and answers:
**what drives bike rentals, and when is demand highest?**

**Live app:** https://mkh-bike-sharing.streamlit.app/

## What the app shows
- **4 KPIs:** total rentals, average per hour, busiest hour, share of registered users
- **Charts:** rentals by hour (working day vs weekend), casual vs registered users, by month and year,
  by weather, by temperature, and a weekday-vs-hour heatmap
- **Filters:** year, season, weather, day type, and an option to view sample data
- **Conclusion:** the main findings in plain words, with a recommendation

## Notebook
`bike-sharing-analysis.ipynb` holds the full analysis: data checks, cleaning, and seven questions with charts and written answers.

## Data
UCI Bike Sharing Dataset, `hour.csv` (17,379 rows):
https://archive.ics.uci.edu/dataset/275/bike+sharing+dataset

## Run locally
    uv sync
    uv run streamlit run app.py
