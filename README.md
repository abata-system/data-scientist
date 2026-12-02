# Data Science – Abata Saudi Fried Chicken

Folder ini menggabungkan seluruh pekerjaan Learning Path Data Science untuk Capstone Abata Saudi Fried Chicken (Tim A26-CS162), terdiri atas Task A dan Task B.

## Struktur

```text
data-science/
├── README.md
├── requirements.txt
├── shared/
│   ├── menu_catalog.csv
│   ├── addon_catalog.csv
│   └── data_dictionary.csv
├── task-a-website/
│   ├── notebooks/task_a_website.ipynb
│   ├── data/raw/
│   ├── data/processed/
│   ├── src/
│   ├── app/streamlit_app.py
│   ├── reports/figures/
│   ├── docs/
│   └── tests/
└── task-b-genai/
    ├── notebooks/task_b_genai.ipynb
    ├── data/raw/
    ├── data/processed/
    ├── data/splits/
    ├── src/
    ├── reports/figures/
    ├── docs/
    └── tests/
```

## Pembagian lingkup

### Task A – Website/System Data
Mendukung katalog menu, add-on, pesanan online/offline, dan pengelolaan pesanan. Meliputi identifikasi kebutuhan data, business questions, data gathering, pembuatan data pesanan sintetis, assessing, cleaning, data dictionary, analisis deskriptif, visualisasi, validasi, dokumentasi, handover, serta dashboard Streamlit sebagai pengembangan pendukung.

Mulai dari [`task-a-website/README.md`](task-a-website/README.md).

### Task B – Data for Gen AI
Menyiapkan dataset pertanyaan pelanggan sintetis untuk empat intent (`tanya_produk`, `pemesanan`, `keluhan`, `lainnya`), melakukan labeling, assessing, cleaning, analisis distribusi kelas, penanganan imbalance, train-test split berbasis skenario, validasi, baseline comparison untuk dukungan evaluasi, visualisasi confusion matrix dan metrik, test set out-of-scope, dokumentasi, dan handover ke Next-Gen AI Engineer.

Mulai dari [`task-b-genai/README.md`](task-b-genai/README.md).

## Tech stack

| Area | Teknologi |
|---|---|
| Data processing | pandas, NumPy |
| Static visualization | Matplotlib, Seaborn |
| Interactive dashboard | Streamlit, Plotly |
| Text classification baseline | scikit-learn, TF-IDF, Logistic Regression, LinearSVC |
| Notebook | Jupyter, IPython |
| Testing | pytest |

Matplotlib dan Seaborn mendukung visualisasi analisis statis pada notebook dan folder laporan. Plotly digunakan untuk grafik interaktif pada dashboard Streamlit Task A.

## Sumber data dan batasan utama

- Dokumen Use Case Abata dan Project Plan Tim A26-CS162 menjadi dasar konteks usaha, masalah pemesanan manual, alur pelanggan/pemilik, kebutuhan asisten AI, dan pembagian tanggung jawab.
- Katalog menu dan add-on berasal dari gambar menu yang diberikan pengguna; harga perlu dikonfirmasi pemilik.
- Dataset transaksi dan pertanyaan pelanggan dibuat secara sintetis.
- Tidak ada data transaksi aktual, data keuangan, percakapan DM, atau identitas pelanggan nyata.
- Hasil analisis sintetis tidak boleh dipresentasikan sebagai pola bisnis atau perilaku pelanggan aktual.

## Batas peran

**Data Science Specialist:** pengumpulan, penilaian, pembersihan, penyusunan dataset, business questions, analisis, visualisasi, interpretasi, rekomendasi, validasi, dan handover data.

**Next-Gen AI Engineer:** preprocessing final untuk model, pengembangan dan evaluasi model klasifikasi final, tuning, generative AI, prompt, RAG, embedding, vector database, refusal behavior, serta REST API.

Perbandingan model dilakukan sebagai kolaborasi DS dan Next-Gen AI Engineer. Baseline pada Task B merupakan dukungan eksploratif DS, bukan pengganti model produksi.

## Menjalankan

Install seluruh dependency dari folder ini:

```bash
pip install -r requirements.txt
```

Jalankan notebook:
- Task A: `task-a-website/notebooks/task_a_website.ipynb`
- Task B: `task-b-genai/notebooks/task_b_genai.ipynb`

Lihat README masing-masing task untuk perintah pipeline, dashboard, pengujian, dan batasan data.
