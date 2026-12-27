"""Predict page: simulated estimates based on historical orders (no model training)."""
import streamlit as st

from src.data_loader import options

MIN_SIMILAR_ORDERS = 10


def render(df):
    st.header("Predict (simulated)")
    st.caption("Estimates use simple lookups on past orders. No machine learning model is trained at this stage.")

    c1, c2 = st.columns(2)
    category = c1.selectbox("Product category", options(df, "product_category"))
    payment = c2.selectbox("Payment method", options(df, "payment_method"))
    quantity = c1.number_input("Quantity", min_value=1, max_value=50, value=3)
    unit_price = c2.number_input("Unit price", min_value=1.0, value=300.0, step=10.0)
    discount = c1.slider("Discount", 0.0, 0.5, 0.10, 0.01)
    delivery = c2.slider("Expected delivery days", int(df["delivery_days"].min()),
                         int(df["delivery_days"].max()), 6)

    if not st.button("Estimate"):
        return

    revenue = quantity * unit_price * (1 - discount)

    similar = df[
        (df["delivery_days"] == delivery)
        & (df["payment_method"] == payment)
        & (df["product_category"] == category)
    ]
    if len(similar) < MIN_SIMILAR_ORDERS:
        similar = df[(df["delivery_days"] == delivery) & (df["payment_method"] == payment)]

    rating = similar["customer_rating"].mean() if len(similar) else df["customer_rating"].mean()

    r1, r2 = st.columns(2)
    r1.metric("Estimated order revenue", f"{revenue:,.2f}",
              help="quantity × unit price × (1 − discount)")
    r2.metric("Estimated customer rating", f"{rating:.2f} / 5",
              help=f"Average of {len(similar):,} past orders with the same delivery days and payment method")
