# Business Questions – Task B

## Konteks
Use Case Abata menyatakan pelanggan membutuhkan informasi menu dan proses pemesanan, sedangkan pemilik menangani pemesanan online melalui DM Instagram/Threads dan pencatatan manual. Project Plan merencanakan asisten AI untuk pertanyaan umum tentang menu, harga, ketersediaan produk, dan cara pemesanan.

## Pertanyaan bisnis
1. Intent apa yang perlu dikenali agar pertanyaan pelanggan dapat diarahkan ke alur yang tepat?
2. Apakah dataset mencakup minimal empat intent yang disepakati?
3. Apakah setiap label memiliki definisi dan contoh yang tidak tumpang tindih?
4. Bagaimana distribusi data pada setiap intent dan apakah terjadi ketidakseimbangan?
5. Apakah terdapat teks kosong, duplikasi, kesalahan ejaan, atau label nonstandar?
6. Apakah pembagian training-testing mempertahankan seluruh intent dan mencegah kebocoran pertanyaan dari skenario yang sama?
7. Bagaimana kinerja dua konfigurasi baseline dengan split dan metrik yang sama?
8. Bagaimana pertanyaan keluhan dan pertanyaan di luar konteks harus diarahkan?

## Kegunaan hasil
Hasilnya membantu Gen AI Engineer memilih pendekatan model, menyiapkan routing intent, menyusun prompt/RAG, serta mengevaluasi jawaban dan penolakan chatbot. Analisis tidak digunakan untuk menyimpulkan frekuensi pertanyaan pelanggan aktual karena seluruh data pertanyaan dibuat secara sintetis.
