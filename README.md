# E-commerce Sales Analytics Dashboard

**Course:** Programming for AI (Assignment 2)
**Student:** Bareera Tahir (Reg. 51490)
**Instructor:** Ms. Izza Yaqoob

An interactive Streamlit dashboard for exploring e-commerce sales data. Users must register and log in before
accessing the dashboard. User accounts are stored in a SQLite database and passwords are stored only as salted
PBKDF2-SHA256 hashes.

This is the initial version for Assignment 2. The dashboard uses real sales data with simulated predictions.
Model training will be added in the final project.

## Dataset

- **File:** `data/ecommerce_sales_analytics_5000.csv`
- **Size:** 5,000 orders, 12 columns (order date, product category, region, quantity, unit price, discount,
  payment method, delivery days, customer rating, revenue)
- **Source:** e-commerce sales analytics dataset (provided for this course)
- **Data quality:** no missing values or duplicates. Revenue is consistent with quantity × unit price × (1 − discount).
  About 64% of order dates fall after the current date. These rows are flagged and excluded from time-based charts.

## Features

- **Signup** with validation: username format, email format, password strength, password confirmation,
  and duplicate checks.
- **Login** with validation. Credentials are checked against the database.
- **Overview:** KPIs, revenue by category, and monthly revenue.
- **Explore:** interactive filters, grouping, metric selection, and a scatter chart.
- **Predict (simulated):** estimates revenue and customer rating from historical lookups.
- **About the data:** dataset description and a data cleaning summary.

## Project structure

```
ecommerce-sales-dashboard/
├── app.py                  # Entry point: streamlit run app.py
├── requirements.txt        # Python dependencies
├── .env.example            # Example environment configuration
├── .gitignore              # Files excluded from GitHub
├── data/
│   └── ecommerce_sales_analytics_5000.csv
├── src/
│   ├── config.py           # Settings and paths
│   ├── database.py         # SQLite user table and queries
│   ├── security.py         # Password hashing and verification
│   ├── validators.py       # Input validation
│   ├── auth_views.py       # Login and signup screens
│   ├── data_loader.py      # Dataset loading and helpers
│   └── views/              # Dashboard pages
│       ├── overview.py
│       ├── explore.py
│       ├── predict.py
│       └── about.py
└── tests/
    └── test_core.py        # Unit tests for security and validation
```

## Installation

Requires Python 3.9 or newer.

```bash
# 1. Clone the repository
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>

# 2. Create and activate a virtual environment
python -m venv venv
# Windows:
venv\Scripts\activate
# macOS / Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. (Optional) Create your environment file
cp .env.example .env
```

## Running the application

```bash
streamlit run app.py
```

Open the URL shown in the terminal (usually http://localhost:8501). Create an account on the **Sign up** tab, then
log in on the **Login** tab.

The SQLite database file (`users.db`) is created automatically on first run.

## Running the tests

```bash
python -m unittest discover tests
```

## Security notes

- Passwords are hashed with PBKDF2-SHA256 (310,000 iterations) and a random 16-byte salt per user. Plain-text
  passwords are never stored.
- Sensitive files are excluded by `.gitignore`: the virtual environment, `.env`, the database (`*.db`), and
  Streamlit secrets.
- Do not commit real user records or credentials to GitHub.
