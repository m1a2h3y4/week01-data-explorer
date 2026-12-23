# Week 01 – Data Explorer

## Overview
A command-line data exploration tool built using Python and Pandas. It analyzes CSV datasets and generates useful visualizations.

## Dataset
IBM HR Analytics Employee Attrition & Performance dataset.

- Source: [Kaggle – IBM HR Analytics](https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset)
- Records: 1,470
- Columns: 35

## Features
- Reads CSV files from the command line.
- Displays number of rows and columns.
- Displays column data types.
- Detects missing values.
- Generates summary statistics.
- Creates three charts:
  - Age distribution.
  - Correlation heatmap.
  - Average monthly income by department.

## Installation

```bash
uv sync --dev
```

## Run the Data Explorer

```bash
uv run python -m week01_data_explorer.explorer src/week01_data_explorer/WA_Fn-UseC_-HR-Employee-Attrition.csv
```

## Run Tests

```bash
uv run pytest -q
```

## Run Ruff

```bash
uv run ruff check .
```

## Output
Charts are saved in the `outputs/` folder.

## Technologies
Python, Pandas, Matplotlib, Seaborn, Pytest, Ruff and uv.