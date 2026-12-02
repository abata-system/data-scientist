# Model Evaluation Support

## Tujuan
Project Plan menetapkan evaluasi model klasifikasi pertanyaan menggunakan accuracy, precision, recall, dan F1-score, serta perbandingan minimal dua model/konfigurasi dengan metrik yang sama oleh Next-Gen AI Engineer dan Data Science Specialist.

## Baseline eksploratif dalam folder DS
Untuk menyediakan titik awal evaluasi yang dapat direproduksi, folder ini membandingkan:
1. TF-IDF word n-gram (1,2) + Logistic Regression.
2. TF-IDF word n-gram (1,2) + LinearSVC.

Keduanya memakai split train/test yang sama dan `class_weight='balanced'`. Metrik utama untuk pemilihan adalah Macro F1 karena empat intent merupakan kelas yang perlu diperhatikan secara seimbang. Accuracy, Macro Precision, Macro Recall, dan Weighted F1 juga dicatat.

## Interpretasi dan batasan
- Hasil baseline adalah dukungan eksploratif DS, bukan model produksi.
- Dataset sintetis dibuat dengan pola skenario terkontrol sehingga metrik dapat lebih tinggi atau lebih rendah dibanding performa pada pertanyaan pelanggan nyata.
- Gen AI Engineer tetap bertanggung jawab pada model final, preprocessing final, tuning, confidence threshold, dan integrasi.
- Hasil evaluasi final harus dihitung ulang setelah model final diuji pada split yang disepakati bersama.

Output:
- `../reports/model_comparison.csv`
- `../reports/classification_report_model_1.csv`
- `../reports/classification_report_model_2.csv`
- `../reports/confusion_matrix_model_1.csv`
- `../reports/confusion_matrix_model_2.csv`
- `../reports/figures/`


## Hasil eksperimen saat paket disusun
Kedua konfigurasi memperoleh skor yang sama pada metrik yang dicatat. Karena itu, tidak ada pemenang tunggal berdasarkan skor. Logistic Regression dapat dipertimbangkan sebagai kandidat awal karena menyediakan `predict_proba` untuk proses kalibrasi confidence berikutnya. Probabilitas tersebut tetap harus dikalibrasi dan diuji sebelum digunakan sebagai confidence threshold untuk routing. Keputusan produksi berada pada Gen AI Engineer setelah pengujian tambahan.
