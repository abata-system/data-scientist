# Task B – Data Science untuk Kebutuhan Gen AI Abata

**Learning Path:** Data Science Specialist  
**Project:** Abata Saudi Fried Chicken – A26-CS162  
**Peran:** persiapan data, analisis, validasi, evaluasi pendukung, dan handover kepada Next-Gen AI Engineer.  
**Status data:** seluruh pertanyaan pada dataset utama dan test set out-of-scope adalah **SINTETIS**.

## 1. Tujuan dan konteks

Project Plan menyatakan bahwa aplikasi Abata direncanakan memiliki asisten AI untuk membantu menjawab pertanyaan umum pelanggan mengenai menu, harga, ketersediaan produk, dan cara pemesanan. Project Plan juga menetapkan dataset sintetis pertanyaan pelanggan, analisis kualitas/struktur/distribusi/kecukupan data, model klasifikasi intent, evaluasi dengan accuracy, precision, recall, F1-score, serta perbandingan minimal dua model/konfigurasi sebagai pekerjaan bersama DS dan Next-Gen AI Engineer.

Folder ini berfokus pada sisi Data Science. DS menyiapkan dataset dan taxonomy intent, memeriksa kualitas dan distribusi, menyiapkan train-test split, memvalidasi data, menyediakan baseline pembanding, serta menyerahkan dataset dan rekomendasi kepada Gen AI Engineer.

## 2. Empat intent yang digunakan

| Intent | Definisi | Rute rekomendasi |
|---|---|---|
| `tanya_produk` | Menu, harga, add-on, kategori, dan ketersediaan | RAG/katalog bersama |
| `pemesanan` | Cara memilih menu, menentukan jumlah, mengirim pesanan, pembayaran manual, status, pengambilan/kurir | Panduan prosedur/alur website |
| `keluhan` | Kendala atau keluhan terkait pesanan dan pembayaran | Handoff ke pemilik/admin |
| `lainnya` | Pertanyaan di luar konteks Abata | Penolakan sopan dan redirect |

Definisi rinci dan aturan labeling tersedia di `docs/intent_taxonomy.md`.

## 3. Sumber data dan pembuatan dataset

- Dokumen Use Case Abata dan Project Plan Tim A26-CS162 sebagai sumber konteks usaha dan alur layanan.
- `../shared/menu_catalog.csv` dan `../shared/addon_catalog.csv` sebagai referensi produk yang sama dengan Task A.
- Pertanyaan dibuat secara sintetis berdasarkan skenario menu, harga, add-on, prosedur pemesanan, keluhan, dan topik di luar konteks.
- Tidak ada DM Instagram/Threads, percakapan aktual, identitas pelanggan, nomor telepon, atau transaksi nyata yang digunakan.

Generator dan sumber dijelaskan pada `docs/source_register.md`.

## 4. Ringkasan dataset

- Baris bersih: **340**
- Baris training: **272**
- Baris testing: **68**
- Intent: **4 kelas**
- Rasio split: **80:20 per intent**
- Strategi split: pemisahan berdasarkan `scenario_id` untuk mengurangi kebocoran pertanyaan dari skenario yang sama.
- Random state: **42**

### Distribusi kelas setelah cleaning

| Intent | Jumlah | Persentase |
|---|---:|---:|
| tanya_produk | 120 | 35.29% |
| pemesanan | 100 | 29.41% |
| keluhan | 70 | 20.59% |
| lainnya | 50 | 14.71% |

Rasio kelas terbesar terhadap terkecil: **2.40**. Distribusi ini sengaja dibuat tidak seimbang sebagai skenario demonstrasi, bukan proporsi pertanyaan pelanggan aktual.

## 5. Data assessing dan cleaning

Tahap assessing menemukan anomali QA buatan seperti duplikasi, teks kosong, alias label, dan spasi berlebih. Temuan ini sengaja disisipkan oleh generator untuk membuktikan proses quality checking.

Cleaning mencakup:
1. Normalisasi Unicode dan whitespace.
2. Penghapusan teks kosong.
3. Normalisasi alias label.
4. Penghapusan pertanyaan duplikat.
5. Mempertahankan teks Bahasa Indonesia yang alami.

Lihat `reports/data_assessment_summary.json` dan `reports/cleaning_log.csv`.

## 6. Imbalance handling dan feature engineering

Karena distribusi kelas sintetis tidak seimbang, baseline menggunakan `class_weight='balanced'` pada Logistic Regression dan LinearSVC. Tidak dilakukan oversampling pada test set.

Feature engineering baseline:
- Normalisasi Unicode dan whitespace.
- TF-IDF word n-gram (1,2).
- Perbandingan dua classifier dengan representasi teks dan split yang sama.

Tidak dilakukan augmentasi otomatis agar tidak menambah label noise atau parafrase artifisial. Pengembangan fitur lanjutan dapat dilakukan setelah hasil pada data uji ditinjau.

## 7. Train-test split dan validasi

| Split | Jumlah |
|---|---:|
| Train | 272 |
| Test | 68 |

Split dilakukan per intent berdasarkan `scenario_id`. Satu skenario tidak boleh muncul sekaligus pada train dan test. Hasil integritas split ada di `reports/split_integrity.json`.

Aturan validasi:
- ID pertanyaan unik.
- Teks tidak kosong dan tidak duplikat.
- Label sesuai taxonomy.
- Semua data diberi penanda sintetis.
- Keempat intent muncul di train dan test.
- Tidak ada scenario leakage.

Hasil: **10/10 aturan PASS**.

## 8. Baseline model comparison – dukungan evaluasi DS

Dua konfigurasi baseline dibandingkan pada split dan metrik yang sama:

1. TF-IDF word n-gram (1,2) + Logistic Regression.
2. TF-IDF word n-gram (1,2) + LinearSVC.

| Konfigurasi | Accuracy | Macro Precision | Macro Recall | Macro F1 | Weighted F1 |
|---|---:|---:|---:|---:|---:|
| TF-IDF word (1,2) + Logistic Regression | 0.9706 | 0.9714 | 0.9500 | 0.9575 | 0.9694 |
| TF-IDF word (1,2) + LinearSVC | 0.9706 | 0.9714 | 0.9500 | 0.9575 | 0.9694 |

Kedua konfigurasi menghasilkan skor yang sama pada eksperimen ini, sehingga tidak ada pemenang tunggal berdasarkan metrik. Logistic Regression dapat dipertimbangkan sebagai kandidat awal karena menyediakan `predict_proba` untuk kalibrasi confidence, tetapi probabilitas wajib dikalibrasi dan threshold harus diuji sebelum routing produksi. Ini bukan penetapan model produksi. Seluruh skor berasal dari data sintetis dan tidak menunjukkan performa pada pelanggan nyata.

Laporan klasifikasi dan confusion matrix tersedia di folder `reports/`.

## 9. Visualisasi dan tech stack

| Kebutuhan | Library/teknologi | Penggunaan |
|---|---|---|
| Pengolahan data | pandas, NumPy | Cleaning, transformasi, dan analisis teks |
| Klasifikasi baseline | scikit-learn | TF-IDF, Logistic Regression, LinearSVC, metrik evaluasi |
| Visualisasi statis | Matplotlib, Seaborn | Distribusi kelas, kualitas data, train-test, confusion matrix, dan metrik per kelas |
| Notebook | Jupyter, IPython | Dokumentasi tahapan dan hasil eksekusi |
| Pengujian | pytest | Pengujian pipeline dan validasi |

Grafik disimpan di `reports/figures/` dan tertanam sebagai output pada notebook.

| File | Isi visualisasi |
|---|---|
| `class_distribution.png` | Distribusi empat intent |
| `data_quality_issues.png` | Temuan kualitas dataset raw |
| `cleaning_row_comparison.png` | Jumlah data sebelum dan sesudah cleaning |
| `train_test_class_distribution.png` | Perbandingan distribusi intent train dan test |
| `model_metric_comparison.png` | Perbandingan metrik dua baseline |
| `confusion_matrix_model_1.png` | Confusion matrix Logistic Regression |
| `confusion_matrix_model_2.png` | Confusion matrix LinearSVC |
| `per_class_f1_comparison.png` | F1-score masing-masing intent pada kedua model |

## 10. Out-of-scope refusal test set

Disediakan **20 pertanyaan** di luar konteks usaha pada `data/raw/out_of_scope_refusal_test_cases.csv`. Kolom respons aktual dan hasil penilaian sengaja kosong sampai chatbot final diuji oleh Gen AI Engineer. Target pengujian adalah chatbot menolak secara sopan dan mengarahkan pengguna kembali ke topik menu, harga, ketersediaan, atau pemesanan Abata.

## 11. Handover kepada Next-Gen AI Engineer

File utama:
- `data/processed/customer_questions_clean.csv`
- `data/splits/train.csv`
- `data/splits/test.csv`
- `data/processed/intent_taxonomy.csv`
- `data/processed/intent_route_mapping.csv`
- `data/raw/out_of_scope_refusal_test_cases.csv`
- `data/processed/label_review_template.csv` (sampel untuk review manusia)\n- `docs/data_dictionary.csv`
- `reports/class_distribution.csv`
- `reports/model_comparison.csv`

Gen AI Engineer menentukan preprocessing final, arsitektur/model produksi, tuning, confidence threshold, prompt, RAG, vector database, refusal behavior, REST API, dan integrasi dengan backend bersama Full-stack Developer.

## 12. Menjalankan proyek

Jalankan perintah dari folder `data-science/task-b-genai/`:

```bash
pip install -r requirements.txt
python src/pipeline.py --all
python src/model_benchmark.py
pytest
```

Buka satu notebook terpadu `notebooks/task_b_genai.ipynb` menggunakan Jupyter atau VS Code, lalu jalankan seluruh sel dari atas ke bawah. Notebook sudah dijalankan dan output eksekusinya disimpan.

## 13. Batasan

- Data sintetis tidak mewakili frekuensi atau variasi percakapan pelanggan aktual.
- Label skenario perlu ditinjau manusia sebelum digunakan pada model final; gunakan `data/processed/label_review_template.csv`.
- Ketersediaan produk memerlukan data status terbaru; katalog menu saja tidak membuktikan stok.
- Baseline hanya eksperimen pendukung DS.
- Dataset out-of-scope disiapkan untuk diuji, bukan bukti chatbot sudah berhasil menolak semua pertanyaan di luar konteks.


## 14. Hasil eksekusi dan pengujian

- Data validation: **10/10 aturan PASS**.
- Unit test: **4/4 test PASS**.
- Notebook: seluruh **24 code cell** berhasil dieksekusi dan output tersimpan.
- Grafik: **8 file PNG** dihasilkan pada `reports/figures/`.
- Train-test: 272 data training dan 68 data testing, tanpa scenario leakage.

Seluruh skor evaluasi berasal dari dataset sintetis dan tidak menunjukkan performa pada pelanggan nyata.
