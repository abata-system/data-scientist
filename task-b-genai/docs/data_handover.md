# Data Handover to Next-Gen AI Engineer

## File utama
| File | Kegunaan |
|---|---|
| `data/processed/customer_questions_clean.csv` | Dataset pertanyaan bersih dan berlabel |
| `data/splits/train.csv` | Data training |
| `data/splits/test.csv` | Data testing yang disisihkan |
| `data/processed/intent_taxonomy.csv` | Definisi empat intent |
| `data/processed/intent_route_mapping.csv` | Rekomendasi routing intent |
| `data/raw/out_of_scope_refusal_test_cases.csv` | 20 kasus uji pertanyaan di luar konteks |
| `docs/data_dictionary.csv` | Definisi kolom |\n| `data/processed/label_review_template.csv` | Sampel berlabel untuk review manusia sebelum training final |
| `reports/class_distribution.csv` | Distribusi kelas |
| `reports/model_comparison.csv` | Baseline pembanding eksploratif |

## Kontrak handover
- Input model: teks pertanyaan Bahasa Indonesia.
- Target: salah satu dari `tanya_produk`, `pemesanan`, `keluhan`, `lainnya`.
- Model output minimum: `intent` dan `confidence` (format confidence ditentukan oleh model).
- Routing rekomendasi: lihat `intent_route_mapping.csv`.
- `keluhan` diarahkan ke pemilik/admin, bukan dijawab dengan janji otomatis.
- `lainnya` ditangani dengan penolakan sopan dan pengalihan ke topik Abata.
- `tanya_produk` dapat diarahkan ke RAG/katalog bersama. Ketersediaan hanya boleh dijawab bila data status tersedia dan mutakhir.
- `pemesanan` dijawab berdasarkan prosedur yang disetujui dan/atau diarahkan ke alur pemesanan website.
- Jangan gunakan data uji untuk training atau tuning.

## Catatan integrasi
Kontrak API, endpoint, kode error, confidence threshold, dan format final request/response disepakati langsung antara Gen AI Engineer dan Full-stack Developer. Dokumen DS ini menyiapkan kontrak data/intent, bukan menetapkan API final.
