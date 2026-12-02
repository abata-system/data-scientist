# Streamlit Dashboard

## Lokasi aplikasi

```text
task-a-website/app/streamlit_app.py
```

## Menjalankan dashboard

Jalankan dari folder `data-science/task-a-website/`:

```bash
pip install -r requirements.txt
streamlit run app/streamlit_app.py
```

## Tech stack visualisasi

- **Streamlit:** antarmuka dashboard dan filter interaktif.
- **Plotly Express:** grafik interaktif.
- **pandas:** agregasi dan pengolahan data.
- **Matplotlib dan Seaborn:** visualisasi statis pada notebook dan `reports/figures/`.

## Fitur

- Filter rentang tanggal, sumber pesanan, status pembayaran, dan status pesanan.
- KPI jumlah pesanan, nilai seluruh pesanan, nilai pesanan dibayar, dan rata-rata nilai pesanan dibayar.
- Grafik tren pesanan, nilai pesanan menurut kanal, status pesanan, komposisi kanal, dan menu berdasarkan kuantitas.
- Unggah `orders_clean.csv` dan `order_items_clean.csv` untuk mengganti data yang divisualisasikan.

## Dependency khusus deployment

File `app/requirements.txt` disediakan agar layanan hosting yang menginstal dependency berdasarkan lokasi aplikasi dapat memasang paket minimum dashboard.

## Skema unggahan

Gunakan file hasil pipeline pada `data/processed/` sebagai template. Kolom minimum `orders_clean.csv`:
`order_id`, `order_datetime`, `order_source`, `payment_status`, `order_status`, `total_amount`.

Kolom minimum `order_items_clean.csv`:
`order_id`, `menu_id`, `quantity`, `line_total`.

## Integrasi ke website utama

Dashboard Streamlit saat ini merupakan aplikasi demonstrasi terpisah. Jika ingin ditampilkan dari website utama, tim Full-stack perlu menentukan mekanisme hosting dan embedding/tautan. Integrasi tersebut bukan otomatis dan perlu disepakati bersama tim Full-stack.

Seluruh data bawaan bersifat sintetis, bukan transaksi aktual Abata.
