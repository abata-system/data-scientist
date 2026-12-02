# Feature Engineering Support

Feature engineering yang tersedia pada baseline:
- Normalisasi Unicode.
- Trimming dan collapse whitespace.
- TF-IDF word n-gram (1,2).
- `class_weight='balanced'` untuk mengakomodasi distribusi kelas yang tidak seimbang.

Tidak dilakukan:
- Stemming agresif atau penghapusan stopwords secara default, karena dapat menghilangkan konteks pada pertanyaan pendek.
- Augmentasi otomatis dengan parafrase/LLM pada dataset utama, untuk menghindari label noise dan kemiripan artifisial.
- Oversampling pada test set.

Eksperimen tambahan seperti character n-grams, normalisasi slang, atau augmentasi dapat dilakukan oleh Gen AI Engineer dan dibandingkan menggunakan split test yang sama.
