"""Central configuration for the application."""
import os
from datetime import date
from pathlib import Path

from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "ecommerce_sales_analytics_5000.csv"
DB_PATH = Path(os.getenv("DB_PATH", BASE_DIR / "users.db"))

APP_TITLE = "E-commerce Sales Analytics Dashboard"
MIN_PASSWORD_LENGTH = 8
PBKDF2_ITERATIONS = 310_000
TODAY = date.today()
