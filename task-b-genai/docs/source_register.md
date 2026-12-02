# Register Sumber Data – Task B

| Sumber | Pemanfaatan | Status | Batasan |
|---|---|---|---|
| Dokumen Use Case Abata Saudi Fried Chicken, wawancara 26 Oktober 2026 | Masalah pemesanan manual, target pengguna, alur pemesanan, produk utama, dan konteks usaha | Sumber konteks utama | Status validasi use case pada dokumen tercantum belum dikonfirmasi |
| Dokumen Project Plan Asah 2026 Tim A26-CS162 | Rencana asisten AI untuk pertanyaan menu, harga, ketersediaan, dan cara pemesanan; dataset sintetis; pembagian tanggung jawab DS dan Gen AI | Sumber scope utama | Dokumen merupakan rencana proyek, bukan bukti semua fitur sudah berjalan |
| `../shared/menu_catalog.csv` | Nama menu dan harga referensi untuk menyusun pertanyaan produk | Referensi internal bersama | Harga/keterangan perlu konfirmasi pemilik; tidak memuat stok aktual |
| `../shared/addon_catalog.csv` | Nama dan harga add-on untuk menyusun pertanyaan produk | Referensi internal bersama | Harga/keterangan perlu konfirmasi pemilik |
| Generator `src/pipeline.py` | Membuat pertanyaan pelanggan sintetis dan QA fixtures | Data sintetis | Bukan percakapan pelanggan nyata; distribusi kelas ditetapkan untuk demonstrasi |

## Prinsip data
- Tidak menggunakan percakapan DM Instagram/Threads yang berisi informasi pribadi.
- Tidak menggunakan identitas atau nomor telepon pelanggan.
- Semua pertanyaan dalam dataset utama dibuat secara sintetis.
- Distribusi kelas dibuat tidak seimbang secara sengaja untuk mendemonstrasikan pemeriksaan imbalance dan penanganannya.
- Dataset out-of-scope adalah kasus uji perilaku penolakan chatbot, bukan percakapan aktual.
