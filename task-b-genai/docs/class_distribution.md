# Class Distribution and Imbalance Handling

Distribusi kelas diperiksa sebelum pelatihan. Generator menyusun jumlah data sintetis yang berbeda antar kelas sebagai skenario demonstrasi imbalance:
- `tanya_produk`: 120 pertanyaan.
- `pemesanan`: 100 pertanyaan.
- `keluhan`: 70 pertanyaan.
- `lainnya`: 50 pertanyaan.

Rasio kelas terbesar terhadap terkecil adalah 2,4. Distribusi ini merupakan asumsi desain data sintetis, bukan gambaran frekuensi pertanyaan pelanggan Abata.

## Penanganan
Baseline menggunakan `class_weight='balanced'` pada Logistic Regression dan LinearSVC. Pendekatan ini memberi bobot lebih besar pada kelas minoritas saat fitting tanpa mengubah distribusi data uji. Tidak dilakukan oversampling pada data uji.

Jika data primer berizin tersedia kelak, distribusi harus dihitung ulang. Teknik sampling/augmentasi baru dipilih setelah memeriksa jumlah data dan dievaluasi hanya pada test set yang tidak dipakai training.
