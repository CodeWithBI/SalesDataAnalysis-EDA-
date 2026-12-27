"""About page: dataset description and data-cleaning summary."""
import streamlit as st


def render(df):
    st.header("About the data")
    st.markdown(
        """
**Dataset:** E-commerce sales analytics (5,000 orders, 12 columns), stored in `data/`.

**Columns:** order_id, order_date, customer_id, product_category, region, quantity,
unit_price, discount, payment_method, delivery_days, customer_rating, revenue.

**Problem context:** understanding which categories, regions and payment methods drive revenue,
and how delivery time relates to customer satisfaction.
"""
    )

    st.subheader("Data cleaning summary")
    future = int((~df["date_valid"]).sum())
    st.table({
        "Check": [
            "Missing values", "Duplicate order IDs", "Ratings outside 1 to 5",
            "Revenue != quantity × unit price × (1 − discount)", "Orders dated after today",
        ],
        "Result": [
            str(int(df.isna().sum().sum())),
            str(int(df["order_id"].duplicated().sum())),
            str(int((~df["customer_rating"].between(1, 5)).sum())),
            str(int(((df["quantity"] * df["unit_price"] * (1 - df["discount"]) - df["revenue"]).abs() > 0.01).sum())),
            f"{future:,} flagged (kept, excluded from time charts)",
        ],
    })
