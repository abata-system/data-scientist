# Intent Taxonomy – Abata

Taksonomi berikut mengikuti kebutuhan asisten AI dalam Project Plan: pertanyaan umum pelanggan tentang menu, harga, ketersediaan produk, dan cara pemesanan. Untuk memenuhi kebutuhan klasifikasi intent minimal empat kelas pada checklist Gen AI, dataset disusun dengan empat intent.

| Intent | Definisi operasional | Contoh topik | Rekomendasi rute |
|---|---|---|---|
| `tanya_produk` | Pertanyaan mengenai menu, kategori, harga, add-on, dan ketersediaan | Paket nasi, ayam, kulit, sambal, susu kurma | RAG berbasis katalog yang disetujui |
| `pemesanan` | Pertanyaan tentang cara memilih menu, menentukan jumlah, mengirim pesanan, pembayaran manual, status, dan pengambilan/kurir | Alur order online/offline, kode pesanan | Panduan prosedur / alur website |
| `keluhan` | Keluhan tentang pesanan, pembayaran, ketidaksesuaian item, keterlambatan, atau status | Pesanan belum tercatat, salah item | Handoff ke pemilik/admin |
| `lainnya` | Pertanyaan di luar konteks usaha dan layanan pemesanan Abata | Cuaca, tugas kuliah, olahraga, kesehatan, perjalanan | Penolakan sopan dan pengalihan ke topik Abata |

## Aturan pelabelan
1. Label ditentukan berdasarkan maksud utama pertanyaan, bukan kata kunci tunggal.
2. Pertanyaan menu/harga/add-on masuk `tanya_produk`.
3. Pertanyaan cara melakukan pemesanan atau memeriksa status pesanan masuk `pemesanan`.
4. Pertanyaan yang menyampaikan masalah atau ketidakpuasan atas pesanan masuk `keluhan`.
5. Pertanyaan yang tidak dapat dijawab dari konteks usaha Abata masuk `lainnya`.
6. Jika satu pertanyaan memuat beberapa maksud, gunakan maksud yang paling dominan atau tandai untuk review manual.
7. Kategori ketersediaan hanya dapat dijawab jika sumber ketersediaan terbaru tersedia. Dataset katalog saat ini tidak membuktikan stok aktual.

## Batas tanggung jawab
DS menyiapkan dan mendokumentasikan taxonomy serta dataset. Gen AI Engineer bertanggung jawab mengimplementasikan model klasifikasi final, confidence threshold, prompt, RAG, dan API.
