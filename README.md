
# NAV Viewer

This is a Streamlit web application for visualizing portfolio NAV performance and basic return analytics. It helps assess fund performance by calculating key metrics and checking for common data issues.

---

## Features

- Upload and inspect NAV data in CSV format
- Run basic data quality checks (duplicates, missing values, negative NAVs)
- Calculate:
  - Daily returns
  - Cumulative returns
  - Maximum drawdown
  - Annualized volatility
- Generate interactive charts for NAV and return performance
- Compare multiple portfolios and benchmarks

---

## Sample Data Format

The uploaded CSV should have a `Date` column and one or more portfolio columns:

```
Date,Portfolio A,Benchmark
2024-01-01,100,100
2024-01-02,101,100.8
...
```

A sample file (`sample_nav_data.csv`) is included.

---

## Getting Started

### Installation

Install the required Python libraries:

```bash
pip install streamlit pandas plotly numpy
```

### Run the App

```bash
streamlit run app.py
```

Then open your browser to: `http://localhost:8501`

---

## Deploying with Streamlit Cloud

If you want to share the app online:

1. Push this repo to GitHub
2. Go to https://streamlit.io/cloud
3. Click “New app” and select this repository
4. Set the main file as `app.py` and deploy

---

## Files

| File | Description |
|------|-------------|
| `app.py` | Main application script |
| `sample_nav_data.csv` | Sample NAV data for testing |
| `README.md` | Project overview |

---

## Author

Katerina Roza  
[Email](mailto:katerinaroza@outlook.com)
