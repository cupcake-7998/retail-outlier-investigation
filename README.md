# Retail Outlier Investigation

Explore unusually low and high retail values before deciding whether they need attention.

## Live Streamlit app

[Open Retail Outlier Investigation](https://retail-outlier-investigation-5vazmggrge47dnvors5mts.streamlit.app/)

## Overview

The app uses the 1st and 99th percentiles to flag records for review, then pairs a histogram with a box plot to make the distribution easier to inspect.

## Features

- Upload a CSV or use the bundled sample.
- Choose a numeric column.
- View its distribution and percentile-based flags.
- Download the flagged records for review.

## Method

Percentile screening at the 1st and 99th percentiles with histogram and box-plot views.

## Flow diagram

```mermaid
flowchart TD
  A[Load retail CSV] --> B[Choose numeric column]
  B --> C[Find 1st and 99th percentiles]
  C --> D[Plot distribution and flag outer values]
  D --> E[Review or download candidates]
```

**In simple English:** Follow the arrows from the CSV input through the analysis to the report or visualization.

## Concepts and tools in simple English

- **Percentile:** a value below which a chosen share of the data falls.
- **Outlier:** a value far from the common pattern; it may still be real.
- The 1st and 99th percentiles mark candidates for review, not automatic errors.

- **Python:** the programming language used for the app and analysis.
- **Streamlit:** turns Python code into an interactive web page.
- **Pandas:** reads CSV files and works with rows and columns.
- **NumPy:** supports numeric calculations.
- **Matplotlib and Seaborn:** create charts where the project needs them.

## Dataset and input requirements

`retail_customer_orders.csv` contains 1,200 **synthetic** retail-order records created for learning; it is not real customer data. The app loads the copy in this project folder when no upload is provided.

At least one numeric column with valid values is needed.

Sample columns: `CustomerAge`, `AnnualIncome`, `ItemsCount`, `DiscountRate`, `DeliveryDays`, `City`, `OrderChannel`, `ProductCategory`, `Membership`, and `OrderValue`.

## Technology

Python, Streamlit, Pandas, NumPy, Matplotlib, and Seaborn

## Run locally

Python 3.10 or later is recommended.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
streamlit run app.py
```

On macOS or Linux, activate the environment with `source .venv/bin/activate` instead of the PowerShell activation command. Streamlit prints the local URL when the app starts.

Open `app.ipynb` in VS Code or Jupyter for the project guide, sample data, data preview, and code arranged in setup, input, and analysis cells. Use `app.py` as the runnable Streamlit entry point.

## Repository contents

```text
.
|-- app.py
|-- app.ipynb
|-- retail_customer_orders.csv
|-- requirements.txt
|-- README.md
`-- .gitignore
```

## Interpretation and limitations

A flagged record is not necessarily an error. Rare premium purchases and valid edge cases should be investigated, not automatically removed.

This is an educational example. Review data quality and domain context before using results to make decisions.
