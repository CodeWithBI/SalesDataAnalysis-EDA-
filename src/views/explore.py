"""Explore page: interactive filters and grouped charts."""
import streamlit as st

from src.data_loader import options

SUM_METRICS = ["revenue", "quantity"]
MEAN_METRICS = ["customer_rating", "delivery_days", "discount"]


def render(df):
    st.header("Explore")
    c1, c2, c3 = st.columns(3)
    categories = c1.multiselect("Product category", options(df, "product_category"),
                                default=options(df, "product_category"))
    regions = c2.multiselect("Region", options(df, "region"), default=options(df, "region"))
    payments = c3.multiselect("Payment method", options(df, "payment_method"),
                              default=options(df, "payment_method"))

    filtered = df[
        df["product_category"].isin(categories)
        & df["region"].isin(regions)
        & df["payment_method"].isin(payments)
    ]
    st.write(f"{len(filtered):,} orders match the filters.")
    if filtered.empty:
        st.warning("No orders match the selected filters.")
        return

    c4, c5 = st.columns(2)
    metric = c4.selectbox("Metric", SUM_METRICS + MEAN_METRICS)
    group_by = c5.selectbox("Group by", ["product_category", "region", "payment_method"])

    if metric in SUM_METRICS:
        grouped = filtered.groupby(group_by)[metric].sum()
        st.caption(f"Total {metric} per {group_by}")
    else:
        grouped = filtered.groupby(group_by)[metric].mean()
        st.caption(f"Average {metric} per {group_by}")
    st.bar_chart(grouped)

    st.subheader("Discount vs revenue (random sample of 500 orders)")
    sample = filtered.sample(min(len(filtered), 500), random_state=42)
    st.scatter_chart(sample, x="discount", y="revenue")

    with st.expander("Show filtered data (first 200 rows)"):
        st.dataframe(filtered.head(200), use_container_width=True)
