# Data Cleaning

Proses pembersihan:
1. Normalisasi Unicode dan whitespace.
2. Menghapus pertanyaan kosong karena tidak memiliki informasi teks untuk klasifikasi.
3. Menormalisasi alias label ke empat label kanonis.
4. Menghapus pertanyaan duplikat dengan mempertahankan kemunculan pertama.
5. Mempertahankan teks alami Bahasa Indonesia; tidak melakukan stemming atau menghapus stopwords secara agresif.
6. Mempertahankan kolom `data_origin=synthetic`.

Jumlah baris yang terdampak dicatat di `../reports/cleaning_log.csv`.

Preprocessing tambahan seperti tokenisasi khusus, normalisasi slang, atau augmentasi data sebaiknya diuji oleh Gen AI Engineer dan hanya dipakai jika meningkatkan hasil pada data uji yang tidak bocor.
