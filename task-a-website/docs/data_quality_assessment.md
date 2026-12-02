# Data Assessing dan Data Quality Report

## Tujuan
Menilai kelengkapan, struktur, konsistensi, dan kesesuaian data sebelum digunakan untuk pengembangan website dan dashboard.

## Dataset yang dinilai
- `orders_raw.csv`
- `order_items_raw.csv`
- `order_addons_raw.csv`
- `menu_catalog_raw.csv`
- `addon_catalog_raw.csv`

## Hasil pemeriksaan awal
Lihat `../reports/data_assessment_summary.csv` untuk jumlah baris, kolom, sel kosong, duplikasi baris, dan duplikasi key pada setiap dataset.

## Anomali QA yang sengaja disisipkan
Agar tahapan assessing dan cleaning dapat didemonstrasikan, generator menyisipkan beberapa anomali buatan:
- Satu baris order duplikat.
- Satu nilai `order_source` kosong.
- Satu variasi ejaan status `diprosess`.
- Satu `total_amount` yang tidak cocok dengan detail item dan add-on.
- Satu baris detail item duplikat.
- Satu baris detail item dengan quantity nol.

Anomali ini adalah *quality-assurance fixtures* yang dibuat secara sengaja. Anomali tersebut bukan kejadian atau catatan transaksi UMKM.

## Hasil setelah cleaning
Lihat `../reports/cleaning_log.csv` dan `../reports/validation_report.csv`.
