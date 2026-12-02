# Register Sumber Data dan Asumsi

| Sumber | Informasi yang digunakan | Status | Batasan |
|---|---|---|---|
| Dokumen Use Case UMKM Abata Saudi Fried Chicken, wawancara 26 Oktober 2026 | Masalah pemesanan online/offline manual, proses bisnis, pengguna, alur pemesanan, batasan data | Sumber utama proyek | Use Case pada dokumen yang dibaca masih mencantumkan status validasi belum dikonfirmasi |
| Dokumen Project Plan Asah 2026, Tim A26-CS162 | Scope aplikasi, kebutuhan dataset sintetis, analisis data, dan handover ke anggota tim | Sumber utama proyek | Project Plan adalah rencana, bukan bukti bahwa seluruh fitur sudah diimplementasikan |
| Gambar menu Abata yang diberikan pengguna | Nama menu dan harga yang terlihat pada gambar | Referensi awal | Harga, ketersediaan, paket bonus, dan ejaan perlu dikonfirmasi kepada pemilik |
| Dataset pesanan sintetis yang dibuat dalam repository ini | Simulasi transaksi untuk demonstrasi pipeline dan dashboard | Data sintetis | Bukan transaksi aktual, bukan data historis UMKM, dan tidak boleh dipakai untuk klaim performa bisnis nyata |

## Prinsip penggunaan data
1. Tidak ada transaksi aktual, data keuangan, atau identitas pelanggan nyata di repository ini.
2. `customer_ref` adalah identifier sintetis dan tidak dapat digunakan untuk mengidentifikasi orang.
3. Dataset sintetis dibuat dengan seed tetap agar hasil dapat direproduksi.
4. Harga menu diambil dari gambar yang diberikan pengguna dan ditandai `Perlu konfirmasi pemilik`.
5. Jika UMKM memberikan data primer yang diizinkan di kemudian hari, data tersebut harus dipisahkan dari dataset sintetis, diberi izin penggunaan, dan didokumentasikan sumbernya.
