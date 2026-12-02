# Kebutuhan Data dan Pertanyaan Bisnis – Task A

## Konteks masalah
Berdasarkan dokumen Use Case, Abata Saudi Fried Chicken menerima pesanan melalui outlet serta kanal online Instagram dan Threads. Pemesanan dan pencatatan masih dilakukan secara manual. Ketika pesanan online dan pelanggan outlet datang bersamaan, pemilik perlu membagi perhatian antara mencatat pesanan, memastikan pembayaran, mengoordinasikan penyiapan pesanan, dan melayani pelanggan.

## Tujuan DS untuk lingkup website
Menyediakan data terstruktur dan data simulasi yang membantu tim Full-stack membangun serta menguji katalog, pemesanan online/offline, pengelolaan pesanan, pembayaran manual, dan pembaruan status.

## Pertanyaan bisnis yang dapat dijawab oleh data simulasi
1. Apakah struktur dataset telah mencakup atribut minimum yang diperlukan untuk mencatat pesanan online dan offline?
2. Bagaimana distribusi simulasi pesanan menurut sumber pesanan?
3. Bagaimana distribusi simulasi pesanan menurut status pembayaran dan status proses?
4. Menu apa yang paling sering muncul dalam simulasi dataset?
5. Berapa nilai pesanan simulasi menurut kanal dan periode?
6. Apakah total pesanan konsisten dengan jumlah detail item dan add-on?
7. Apakah dataset mencakup variasi yang cukup untuk menguji alur utama website?

## KPI deskriptif pada dashboard
- Jumlah pesanan simulasi.
- Nilai pesanan simulasi.
- Nilai pesanan dengan status pembayaran `Dibayar`.
- Rata-rata nilai pesanan terbayar (AOV simulasi).
- Distribusi pesanan Online/Offline/Tidak diketahui.
- Distribusi status pesanan.
- Jumlah unit produk pada detail pesanan.
- Produk dengan kuantitas tertinggi pada dataset simulasi.

## Batas interpretasi
Semua KPI di atas dihitung dari data sintetis yang dibuat untuk demonstrasi. Angka tidak menggambarkan omzet, volume transaksi, menu terlaris, atau kinerja aktual Abata. Tidak dibuat model forecasting karena data historis aktual tidak tersedia dan prediksi bukan kebutuhan wajib Task A.
