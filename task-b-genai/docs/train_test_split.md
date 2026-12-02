# Train-Test Preparation

- Rasio target: 80% train dan 20% test pada setiap intent.
- Seed: 42.
- Strategi: group-aware split berdasarkan `scenario_id`, dilakukan per intent.
- Semua pertanyaan dari satu skenario tetap berada di satu split untuk mengurangi risiko pertanyaan dengan pola yang sangat mirip tersebar ke train dan test.
- Keempat intent harus muncul pada train dan test.
- Test set tidak digunakan untuk fitting vectorizer atau model.

Jumlah aktual dan pemeriksaan group leakage tersedia di `../reports/train_test_distribution.csv` dan `../reports/split_integrity.json`.
