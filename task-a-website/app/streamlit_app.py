
from pathlib import Path
import sys
import pandas as pd
import streamlit as st
import plotly.express as px

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed"

st.set_page_config(page_title="Abata | DS Business Dashboard", page_icon="🍗", layout="wide")

st.title("Abata Saudi Fried Chicken")
st.subheader("Dashboard Analisis Pesanan – Data Science Task A")
st.warning(
    "MODE DEMONSTRASI: seluruh transaksi pada dataset bawaan adalah data SINTETIS, "
    "bukan transaksi aktual atau laporan penjualan resmi Abata."
)

def load_csv(uploaded_file, default_path):
    if uploaded_file is not None:
        return pd.read_csv(uploaded_file)
    return pd.read_csv(default_path)

def rupiah(value):
    return "Rp" + f"{value:,.0f}".replace(",", ".")

orders_file = st.sidebar.file_uploader("Unggah orders_clean.csv (opsional)", type=["csv"])
items_file = st.sidebar.file_uploader("Unggah order_items_clean.csv (opsional)", type=["csv"])

try:
    orders = load_csv(orders_file, DATA / "orders_clean.csv")
    if items_file is not None:
        items = pd.read_csv(items_file)
    elif orders_file is None:
        items = pd.read_csv(DATA / "order_items_clean.csv")
    else:
        items = pd.DataFrame()
    menu = pd.read_csv(DATA / "menu_catalog.csv")
except Exception as exc:
    st.error(f"Gagal membaca data: {exc}")
    st.stop()

required_orders = {
    "order_id", "order_datetime", "order_source", "payment_status",
    "order_status", "total_amount"
}
missing = required_orders - set(orders.columns)
if missing:
    st.error(f"Kolom wajib pada orders tidak tersedia: {', '.join(sorted(missing))}")
    st.stop()

orders["order_datetime"] = pd.to_datetime(orders["order_datetime"], errors="coerce")
orders["total_amount"] = pd.to_numeric(orders["total_amount"], errors="coerce").fillna(0)
orders = orders.dropna(subset=["order_datetime"]).copy()

if orders.empty:
    st.info("Dataset tidak memiliki baris pesanan yang dapat ditampilkan.")
    st.stop()

st.sidebar.header("Filter Dashboard")
min_date = orders["order_datetime"].min().date()
max_date = orders["order_datetime"].max().date()
date_range = st.sidebar.date_input(
    "Rentang tanggal",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)
if isinstance(date_range, tuple) and len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date, end_date = min_date, max_date

source_options = sorted(orders["order_source"].dropna().astype(str).unique().tolist())
status_options = sorted(orders["order_status"].dropna().astype(str).unique().tolist())
payment_options = sorted(orders["payment_status"].dropna().astype(str).unique().tolist())

selected_sources = st.sidebar.multiselect("Sumber pesanan", source_options, default=source_options)
selected_statuses = st.sidebar.multiselect("Status pesanan", status_options, default=status_options)
selected_payments = st.sidebar.multiselect("Status pembayaran", payment_options, default=payment_options)

filtered = orders[
    (orders["order_datetime"].dt.date >= start_date) &
    (orders["order_datetime"].dt.date <= end_date) &
    (orders["order_source"].astype(str).isin(selected_sources)) &
    (orders["order_status"].astype(str).isin(selected_statuses)) &
    (orders["payment_status"].astype(str).isin(selected_payments))
].copy()

paid = filtered[filtered["payment_status"].astype(str).str.lower() == "dibayar"]
order_count = filtered["order_id"].nunique()
gross_value = filtered["total_amount"].sum()
paid_value = paid["total_amount"].sum()
paid_aov = paid["total_amount"].mean() if len(paid) else 0

c1, c2, c3, c4 = st.columns(4)
c1.metric("Jumlah pesanan", f"{order_count:,}".replace(",", "."))
c2.metric("Nilai seluruh pesanan", rupiah(gross_value))
c3.metric("Nilai pesanan dibayar", rupiah(paid_value))
c4.metric("Rata-rata pesanan dibayar", rupiah(paid_aov))

st.caption("Seluruh nilai adalah hasil simulasi dataset. Nilai pesanan tidak mencakup ongkir, pajak, atau biaya lain.")

left, right = st.columns(2)
with left:
    st.markdown("### Tren jumlah pesanan")
    daily = filtered.assign(order_date=filtered["order_datetime"].dt.date).groupby("order_date").agg(
        order_count=("order_id", "nunique")
    ).reset_index()
    if not daily.empty:
        fig = px.line(daily, x="order_date", y="order_count", markers=True,
                      labels={"order_date": "Tanggal", "order_count": "Jumlah pesanan"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Tidak ada data pada filter yang dipilih.")

with right:
    st.markdown("### Nilai pesanan menurut kanal")
    by_source = filtered.groupby("order_source", dropna=False).agg(
        order_value=("total_amount", "sum")
    ).reset_index()
    if not by_source.empty:
        fig = px.bar(by_source, x="order_source", y="order_value", text_auto=".2s",
                     labels={"order_source": "Sumber pesanan", "order_value": "Nilai pesanan (Rp)"})
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Tidak ada data pada filter yang dipilih.")

left, right = st.columns(2)
with left:
    st.markdown("### Distribusi status pesanan")
    by_status = filtered.groupby("order_status").agg(order_count=("order_id", "nunique")).reset_index()
    if not by_status.empty:
        fig = px.bar(by_status, x="order_status", y="order_count",
                     labels={"order_status": "Status pesanan", "order_count": "Jumlah pesanan"})
        fig.update_layout(xaxis_tickangle=-20)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Tidak ada data status.")

with right:
    st.markdown("### Komposisi sumber pesanan")
    by_channel = filtered.groupby("order_source").agg(order_count=("order_id", "nunique")).reset_index()
    if not by_channel.empty:
        fig = px.pie(by_channel, names="order_source", values="order_count", hole=0.45)
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.info("Tidak ada data kanal.")

st.markdown("### Produk berdasarkan kuantitas pada detail pesanan")
if not items.empty:
    required_items = {"order_id", "menu_id", "quantity", "line_total"}
    if required_items.issubset(items.columns):
        relevant_ids = set(filtered["order_id"])
        filtered_items = items[items["order_id"].isin(relevant_ids)].copy()
        if not filtered_items.empty:
            product_summary = filtered_items.merge(menu[["menu_id", "menu_name"]], on="menu_id", how="left")
            product_summary = product_summary.groupby("menu_name").agg(
                quantity=("quantity", "sum"),
                gross_value=("line_total", "sum")
            ).reset_index().sort_values("quantity", ascending=True).tail(10)
            fig = px.bar(product_summary, x="quantity", y="menu_name", orientation="h",
                         labels={"quantity": "Kuantitas", "menu_name": "Menu"})
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("Tidak ada detail item untuk filter yang dipilih.")
    else:
        st.info("File detail item tidak memiliki kolom minimum yang dibutuhkan.")
else:
    st.info("Unggah file order_items_clean.csv yang berasal dari dataset pesanan yang sama untuk melihat ringkasan produk.")

st.markdown("### Pratinjau pesanan")
display_columns = [c for c in [
    "order_id", "order_datetime", "order_source", "payment_method",
    "payment_status", "order_status", "total_items", "total_amount"
] if c in filtered.columns]
st.dataframe(filtered[display_columns].sort_values("order_datetime", ascending=False), use_container_width=True, hide_index=True)

with st.expander("Definisi indikator dan batasan"):
    st.markdown("""
    - **Jumlah pesanan:** jumlah `order_id` unik setelah filter.
    - **Nilai seluruh pesanan:** penjumlahan `total_amount` seluruh status pada filter.
    - **Nilai pesanan dibayar:** penjumlahan `total_amount` dengan `payment_status = Dibayar`.
    - **Rata-rata pesanan dibayar:** rata-rata nilai order dengan status pembayaran Dibayar.
    - **Produk berdasarkan kuantitas:** agregasi `quantity` dari detail item yang terhubung ke pesanan pada filter.

    Dashboard ini adalah prototipe analitik untuk dataset sintetis. Jangan gunakan hasilnya sebagai klaim performa atau kondisi penjualan aktual UMKM.
    """)
