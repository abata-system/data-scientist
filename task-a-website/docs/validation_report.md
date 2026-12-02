# Data Validation Report

Validasi dilakukan terhadap dataset hasil cleaning dengan `python src/pipeline.py --validate`.

Aturan validasi:
1. `order_id`, `order_item_id`, dan `order_addon_id` harus unik.
2. Quantity pada detail item dan add-on harus lebih dari nol.
3. Seluruh foreign key `order_id`, `menu_id`, dan `addon_id` harus merujuk ke data induk yang tersedia.
4. `total_amount` harus sama dengan jumlah `line_total` item dan add-on.
5. Tanggal pesanan harus dapat dibaca sebagai datetime.
6. Harga pada katalog harus positif.
7. Sumber pesanan harus berada pada kategori Online, Offline, atau Tidak diketahui.

Hasil per aturan tersedia di `../reports/validation_report.csv`. Status PASS berarti aturan tersebut terpenuhi pada data yang diuji. Validasi ini menguji konsistensi dataset sintetis, bukan kebenaran transaksi aktual.
