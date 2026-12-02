# Data Assessing

Tahap assessing memeriksa:
- Jumlah baris dan kolom.
- Nilai kosong pada teks dan label.
- Duplikasi baris dan teks pertanyaan.
- Label intent yang tidak termasuk taxonomy.
- Panjang teks minimum, median, dan maksimum.
- Distribusi kelas awal.

## QA fixtures
Generator sengaja menyisipkan:
- Satu teks pertanyaan duplikat.
- Satu pertanyaan kosong.
- Dua variasi label nonstandar yang dapat dinormalisasi.
- Satu pertanyaan dengan spasi berlebih.

Temuan ini merupakan anomali buatan untuk menguji pipeline, bukan kesalahan dari pelanggan atau catatan UMKM. Hasil aktual tercatat di `../reports/data_assessment_summary.json`.
