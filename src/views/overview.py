"""Overview page: headline KPIs and summary charts."""
import streamlit as st


def render(df):
    st.header("Overview")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total orders", f"{len(df):,}")
    c2.metric("Total revenue", f"{df['revenue'].sum():,.0f}")
    c3.metric("Avg customer rating", f"{df['customer_rating'].mean():.2f}")
    c4.metric("Avg delivery (days)", f"{df['delivery_days'].mean():.1f}")

    st.subheader("Revenue by product category")
    by_category = df.groupby("product_category")["revenue"].sum().sort_values(ascending=False)
    st.bar_chart(by_category)

    st.subheader("Monthly revenue (valid dates only)")
    monthly = df[df["date_valid"]].groupby("month")["revenue"].sum()
    st.line_chart(monthly)

    excluded = int((~df["date_valid"]).sum())
    if excluded:
        st.info(f"{excluded:,} orders are dated after today and are excluded from the time chart.")
