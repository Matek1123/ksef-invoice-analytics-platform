import pandas as pd
import streamlit as st
import plotly.express as px
from sqlalchemy import create_engine

st.set_page_config(
    page_title="KSeF Invoice Analytics Platform",
    layout="wide"
)

DB_URL = "postgresql+psycopg2://admin:admin@localhost:5432/ksefdb"
engine = create_engine(DB_URL)


@st.cache_data
def load_data():
    return pd.read_sql("SELECT * FROM invoices", engine)


df = load_data()

st.title("KSeF Invoice Analytics Platform")
st.markdown("Invoice analytics dashboard for XML/KSeF-style invoices")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Invoices", f"{len(df):,}")
col2.metric("Net Amount", f"{df['net_amount'].sum():,.2f} PLN")
col3.metric("VAT Amount", f"{df['vat_amount'].sum():,.2f} PLN")
col4.metric("Gross Amount", f"{df['gross_amount'].sum():,.2f} PLN")

st.divider()

st.subheader("Invoices by Buyer")

buyer_summary = (
    df.groupby("buyer_name", as_index=False)
    .agg(
        invoice_count=("invoice_number", "count"),
        total_gross=("gross_amount", "sum"),
        total_vat=("vat_amount", "sum")
    )
)

fig_buyer = px.bar(
    buyer_summary,
    x="buyer_name",
    y="total_gross",
    title="Gross Amount by Buyer",
    text_auto=".2s"
)

st.plotly_chart(fig_buyer, width="stretch")

st.subheader("VAT Summary")

vat_summary = df[["net_amount", "vat_amount", "gross_amount"]].sum().reset_index()
vat_summary.columns = ["metric", "amount"]

fig_vat = px.bar(
    vat_summary,
    x="metric",
    y="amount",
    title="Net / VAT / Gross Summary",
    text_auto=".2s"
)

st.plotly_chart(fig_vat, width="stretch")

st.subheader("Invoice Data")

st.dataframe(df, width="stretch")
