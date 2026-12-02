# Data Handover untuk Full-stack Developer

## File yang diserahkan
| File | Kegunaan |
|---|---|
| `data/processed/menu_catalog.csv` | Referensi awal katalog menu |
| `data/processed/addon_catalog.csv` | Referensi awal add-on |
| `data/processed/orders_clean.csv` | Data simulasi level pesanan |
| `data/processed/order_items_clean.csv` | Detail item per pesanan |
| `data/processed/order_addons_clean.csv` | Detail add-on per pesanan |
| `docs/data_dictionary.csv` | Definisi kolom dan tipe data |
| `reports/validation_report.csv` | Hasil validasi struktur dan konsistensi |

## Kontrak data minimum
- Gunakan `order_id` sebagai identifier pesanan.
- Gunakan `menu_id` dan `addon_id` untuk merujuk katalog.
- `total_amount` dihitung sebagai `items_subtotal + addons_subtotal`.
- `order_source` memiliki nilai Online, Offline, atau Tidak diketahui.
- `data_origin` harus tetap dipertahankan untuk membedakan data sintetis.
- Jangan menampilkan data sintetis sebagai transaksi nyata.
- Harga katalog perlu dikonfirmasi pemilik sebelum digunakan sebagai harga produksi.

## Catatan integrasi
Skema ini merupakan rancangan data untuk mendukung kebutuhan aplikasi dan demonstrasi. Tim Full-stack dapat menyesuaikan tipe data atau nama field sesuai skema database final, tetapi perubahan harus didokumentasikan dan menjaga konsistensi relasi serta perhitungan total.
