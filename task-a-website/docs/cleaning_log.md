# Cleaning Log

Pembersihan dilakukan melalui `src/pipeline.py` dan dapat direproduksi dengan:

```bash
python src/pipeline.py --clean
```

| Dataset | Temuan | Tindakan |
|---|---|---|
| orders | `order_id` duplikat | Menghapus duplikasi dengan mempertahankan kemunculan pertama |
| orders | `order_source` kosong | Mengisi dengan kategori `Tidak diketahui`, bukan menebak sumber |
| orders | Ejaan status tidak konsisten | Menormalisasi `diprosess` menjadi `Diproses` |
| orders | Total tidak konsisten dengan detail | Menghitung ulang total dari detail item dan add-on |
| order_items | `order_item_id` duplikat | Menghapus duplikasi dengan mempertahankan kemunculan pertama |
| order_items | Quantity nol/kosong/tidak valid | Menghapus baris yang tidak memenuhi aturan quantity positif |
| order_items | Harga dan subtotal | Mengambil harga katalog dan menghitung ulang `line_total` |
| order_addons | Harga dan subtotal | Mengambil harga katalog dan menghitung ulang `line_total` |

Jumlah baris yang terdampak aktual dicatat di `../reports/cleaning_log.csv`.
