# Abata Saudi Fried Chicken – Data Science Task A

**Capstone:** Asah 2026 – Tim A26-CS162  
**Learning Path:** Data Science Specialist  
**Scope:** Task A – kebutuhan website/sistem pemesanan dan pengelolaan pesanan  
**Status data:** seluruh data transaksi pada repository ini adalah **SINTETIS**.

## 1. Ringkasan proyek

Repository ini berisi pekerjaan Data Science untuk mendukung digitalisasi pemesanan dan pengelolaan pesanan Abata Saudi Fried Chicken. Use Case menjelaskan bahwa pesanan online diterima melalui DM Instagram dan Threads, sedangkan pencatatan pesanan masih dilakukan secara manual. Solusi capstone adalah aplikasi web dengan katalog menu, pemesanan, dashboard admin, pengelolaan pesanan, konfirmasi pembayaran manual, dan pembaruan status.

Peran DS pada Task A adalah:
1. Mengidentifikasi kebutuhan data untuk website.
2. Merumuskan pertanyaan bisnis.
3. Mengumpulkan informasi menu dan menyusun data transaksi sintetis.
4. Melakukan data assessing dan cleaning.
5. Menyusun data dictionary.
6. Menganalisis karakteristik dataset secara deskriptif.
7. Memvalidasi konsistensi data.
8. Mendokumentasikan dan menyerahkan dataset kepada tim Full-stack.
9. Menyediakan dashboard visualisasi Streamlit sebagai pengembangan pendukung/Side Quest.

## 2. Keputusan ruang lingkup

- **Tidak dibuat model prediksi penjualan/forecasting.** Model prediksi bukan kebutuhan wajib Task A dan data transaksi aktual tidak tersedia. Membuat model dari data sintetis berisiko menghasilkan prediksi yang tidak mewakili kondisi bisnis.
- **Streamlit disediakan sebagai dashboard analitik demonstrasi.** Dashboard tidak dianggap sebagai sistem pelaporan resmi UMKM.
- **Tidak ada data transaksi, keuangan, atau identitas pelanggan nyata.**
- Harga menu mengikuti gambar menu yang diberikan pengguna dan berstatus `Perlu konfirmasi pemilik`.

## 3. Struktur folder Task A

```text
task-a-website/
├── app/
│   ├── streamlit_app.py
│   └── requirements.txt
├── data/
│   ├── raw/
│   └── processed/
├── docs/
├── notebooks/
│   └── task_a_website.ipynb
├── references/
├── reports/
│   └── figures/
├── src/
├── tests/
└── requirements.txt
```

Katalog menu dan add-on bersama disimpan secara kanonis di `../shared/`.

## 4. Tech stack Data Science dan visualisasi

| Kebutuhan | Library/teknologi | Penggunaan |
|---|---|---|
| Pengolahan data | pandas, NumPy | Membaca, membersihkan, menggabungkan, dan menganalisis dataset |
| Visualisasi statis | Matplotlib, Seaborn | Grafik tren, distribusi, perbandingan, dan kualitas data |
| Dashboard interaktif | Streamlit, Plotly | KPI, filter, dan grafik interaktif untuk demonstrasi |
| Notebook | Jupyter, IPython | Dokumentasi tahapan dan hasil eksekusi |
| Pengujian | pytest | Pengujian pipeline dan validasi |

Matplotlib dan Seaborn merupakan library visualisasi pendukung analisis. Plotly digunakan pada dashboard Streamlit. Checklist tugas tidak mewajibkan library visualisasi tertentu, tetapi penyajian temuan dan dashboard interaktif mendukung kebutuhan analisis dan penyampaian hasil DS.

## 5. Menjalankan proyek

Jalankan perintah dari folder `data-science/task-a-website/`.

### A. Persiapan environment

Python 3.10 atau lebih baru direkomendasikan.

```bash
python -m venv .venv
```

Aktifkan environment:

Windows:
```powershell
.venv\Scripts\activate
```

macOS/Linux:
```bash
source .venv/bin/activate
```

Install dependency:

```bash
pip install -r requirements.txt
```

### B. Menjalankan pipeline lengkap

```bash
python src/pipeline.py --all
```

Pipeline akan membuat data transaksi sintetis, melakukan assessing, cleaning, validasi, dan membuat ringkasan analisis deskriptif.

### C. Menjalankan notebook terpadu

Buka satu notebook berikut melalui Jupyter atau VS Code:

```text
notebooks/task_a_website.ipynb
```

Jalankan seluruh sel dari atas ke bawah. Notebook ini sudah dijalankan dan output eksekusinya disimpan. Menjalankan ulang notebook akan memperbarui dataset sintetis dan grafik menggunakan seed yang ditetapkan di pipeline.

### D. Menjalankan Streamlit

```bash
streamlit run app/streamlit_app.py
```

Dashboard menyediakan filter tanggal, sumber pesanan, status pembayaran, dan status pesanan. Data dapat diganti melalui unggahan CSV dengan skema yang sesuai.

### E. Menjalankan pengujian

```bash
pytest
```

## 6. Dataset dan sumber

| Dataset | Isi | Asal |
|---|---|---|
| `../shared/menu_catalog.csv` | Nama menu, kategori, dan harga referensi | Gambar menu dari pengguna; perlu konfirmasi pemilik |
| `../shared/addon_catalog.csv` | Add-on dan harga referensi | Gambar menu dari pengguna; perlu konfirmasi pemilik |
| `orders_clean.csv` | Header pesanan sintetis | Dibuat oleh generator proyek |
| `order_items_clean.csv` | Detail item sintetis | Dibuat oleh generator proyek |
| `order_addons_clean.csv` | Detail add-on sintetis | Dibuat oleh generator proyek |

Lihat `docs/source_register.md` dan `docs/data_limitations.md` untuk sumber serta batasan secara lengkap.

## 7. Ringkasan hasil data

- Jumlah pesanan sintetis: **1.200**
- Jumlah pesanan berstatus pembayaran Dibayar: **1.033**
- Periode simulasi: **1–30 November 2026**
- Nilai seluruh pesanan simulasi: **Rp37.770.000**
- Nilai pesanan dengan status Dibayar: **Rp32.859.000**

Angka ini hanya menjelaskan isi dataset sintetis yang dibundel, bukan kinerja aktual Abata.

## 8. Visualisasi yang dihasilkan

Seluruh grafik statis disimpan pada `reports/figures/` dan juga tertanam sebagai output pada notebook.

| File | Isi visualisasi |
|---|---|
| `daily_order_trend.png` | Tren jumlah pesanan harian |
| `top_10_menu_quantity.png` | Sepuluh menu dengan kuantitas tertinggi |
| `orders_by_source.png` | Distribusi pesanan online, offline, dan tidak diketahui |
| `orders_by_status.png` | Distribusi status pesanan |
| `payment_status_distribution.png` | Distribusi status pembayaran |
| `order_value_by_source.png` | Nilai pesanan simulasi berdasarkan kanal |
| `addon_popularity.png` | Kuantitas add-on pada detail pesanan |
| `order_value_distribution.png` | Distribusi nilai total pesanan |
| `raw_data_quality_issues.png` | Missing values dan duplikasi pada data raw |

Seluruh visualisasi bersifat deskriptif dan menggunakan data sintetis.

## 9. Hasil validasi dan pengujian

- Data validation: **15/15 aturan PASS**.
- Unit test: **3/3 test PASS**.
- Notebook: seluruh **21 code cell** berhasil dieksekusi dan output tersimpan.
- Grafik: **9 file PNG** dihasilkan pada `reports/figures/`.

Hasil rinci tersedia pada `reports/validation_report.csv`.

## 10. Handover dan batasan

Dataset bersih, data dictionary, laporan kualitas, dan dokumentasi diserahkan kepada tim Full-stack melalui folder `data/processed/`, `docs/`, dan `reports/`.

Sebelum digunakan sebagai hasil final capstone:
- Konfirmasikan nama menu, harga, dan promo kepada PIC UMKM.
- Sesuaikan dataset sintetis dengan struktur database final yang disepakati tim Full-stack.
- Jangan mengubah label data sintetis menjadi data aktual.
- Pastikan dashboard yang dipublikasikan tetap menampilkan keterangan bahwa dataset demonstrasi bersifat sintetis.
- Jika data primer diperoleh di kemudian hari, perbarui register sumber dan izin penggunaan sebelum analisis.
