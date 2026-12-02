# Data Validation

Validasi otomatis memeriksa:
1. Keunikan `question_id`.
2. Teks pertanyaan tidak kosong.
3. Tidak ada pertanyaan duplikat setelah cleaning.
4. Label hanya berasal dari empat intent.
5. Setiap `scenario_id` hanya memiliki satu label intent.
6. Semua data ditandai sintetis.
7. Semua intent muncul pada train dan test.
8. Tidak ada `scenario_id` yang muncul di kedua split.
9. ID pertanyaan train dan test tidak tumpang tindih.

Hasil per aturan tersedia di `../reports/validation_report.csv`. PASS berarti pemeriksaan struktural tersebut terpenuhi pada dataset sintetis.

Validasi otomatis tidak menggantikan review semantik oleh manusia. Gunakan `../data/processed/label_review_template.csv` untuk meninjau contoh label sebelum dataset dipakai dalam model final.
