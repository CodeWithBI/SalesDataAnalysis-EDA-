"""Loads and prepares the e-commerce sales dataset used by the dashboard."""
import pandas as pd
import streamlit as st

from src.config import DATA_PATH, TODAY


@st.cache_data
def load_sales_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df["order_date"] = pd.to_datetime(df["order_date"], format="%m/%d/%Y")
    # Orders dated after today are flagged, not deleted (see About page)
    df["date_valid"] = df["order_date"] <= pd.Timestamp(TODAY)
    df["month"] = df["order_date"].dt.to_period("M").dt.to_timestamp()
    return df


def options(df: pd.DataFrame, column: str) -> list:
    """Sorted unique values of a column, for filter widgets."""
    return sorted(df[column].dropna().unique().tolist())
