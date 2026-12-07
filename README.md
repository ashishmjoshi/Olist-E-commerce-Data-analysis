# Olist E-Commerce Data Analysis

End-to-end SQL and Python data analysis of the Brazilian E-Commerce Public Dataset by Olist.

## Project Structure

```text
Olist-E-commerce-Data-analysis/
├── README.md
├── .gitignore
├── requirements.txt
├── data/
│   └── raw/               # 9 Olist CSV files (git-ignored)
├── src/
│   └── load_data.py       # Loads CSVs into SQLite or PostgreSQL
├── sql/
│   └── 01_validation.sql  # Row counts and initial sanity checks
├── notebooks/             # Exploratory & analysis notebooks
└── docs/                  # Business questions & cleaning log
```

## Setup

1. Create and activate the virtual environment:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

2. Download the 9 Olist CSV files from Kaggle and place them in `data/raw/`.

3. Load the data into SQLite (creates `olist.db`, git-ignored):

```powershell
python src/load_data.py sqlite
```

4. Optionally load into PostgreSQL by setting `DATABASE_URL`:

```powershell
$env:DATABASE_URL="postgresql+psycopg2://postgres:YOURPASSWORD@localhost:5432/olist"
python src/load_data.py postgres
```
