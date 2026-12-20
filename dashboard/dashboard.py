from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import streamlit as st


DATA_FILE = Path(__file__).resolve().parent / "main_data.csv"
FIRST_DATE = date(2017, 1, 1)
LAST_DATE = date(2018, 1, 31)


@st.cache_data
def load_sales():
    return pd.read_csv(DATA_FILE, parse_dates=["order_purchase_timestamp"])


st.set_page_config(page_title="Dasbor Pemantauan Penjualan UMKM", layout="wide")
st.title("Dasbor Pemantauan Penjualan & Kategori Produk")
st.caption(
    "Pesanan delivered (Januari 2017–Januari 2018) · Nilai penjualan = jumlah price tanpa ongkos kirim · "
    "Sumber: Data Publik Olist sebagai proksi UMKM"
)

raw_sales = load_sales()
all_categories = sorted(raw_sales["category_name"].dropna().unique().tolist())

with st.sidebar:
    st.header("Filter Data")
    selected_dates = st.date_input(
        "Tanggal pembelian",
        value=(FIRST_DATE, LAST_DATE),
        min_value=FIRST_DATE,
        max_value=LAST_DATE,
    )
    selected_categories = st.multiselect(
        "Kategori produk (kosong = semua)",
        options=all_categories,
        default=[],
    )
    st.divider()
    st.caption(
        "Label Data: DATA_PUBLIK_PROKSI (Brazilian E-Commerce Public Dataset by Olist). "
        "Digunakan untuk simulasi pemantauan penjualan UMKM sebelum data primer tersedia."
    )

if len(selected_dates) != 2:
    st.info("Pilih tanggal awal dan akhir.")
    st.stop()

start_date, end_date = selected_dates
sales = raw_sales.loc[
    raw_sales["order_purchase_timestamp"].ge(pd.Timestamp(start_date))
    & raw_sales["order_purchase_timestamp"].lt(pd.Timestamp(end_date + timedelta(days=1)))
]

if selected_categories:
    sales = sales.loc[sales["category_name"].isin(selected_categories)]

if sales.empty:
    st.info("Tidak ada pesanan delivered pada kombinasi filter ini.")
    st.stop()

total_sales = sales["price"].sum()
order_count = sales["order_id"].nunique()
aov = total_sales / order_count if order_count else 0.0
category_sales = sales.groupby("category_name")["price"].sum().sort_values(ascending=False)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Nilai penjualan produk", f"{total_sales:,.2f}")
col2.metric("Jumlah pesanan unik", f"{order_count:,}")
col3.metric("Rata-rata per pesanan (AOV)", f"{aov:,.2f}")
col4.metric("Kategori teratas", category_sales.index[0])

st.subheader("Tren nilai penjualan bulanan")
monthly_sales = sales.groupby(sales["order_purchase_timestamp"].dt.to_period("M"))["price"].sum()
monthly_sales.index = monthly_sales.index.astype(str)
st.line_chart(monthly_sales.rename("Nilai penjualan"))

st.subheader("10 kategori dengan nilai penjualan terbesar")
st.bar_chart(category_sales.head(10).rename("Nilai penjualan"), horizontal=True)
