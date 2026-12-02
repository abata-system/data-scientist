# Penempatan di Repository Organization

Salin folder `data-science/` ini ke root repository organization tim Abata. Hasil akhirnya dapat berada sejajar dengan `frontend/`, `backend/`, dan `gen-ai/`, sesuai keputusan tim.

Contoh:

```text
abata-capstone/
├── frontend/
├── backend/
├── gen-ai/
└── data-science/
    ├── README.md
    ├── shared/
    ├── task-a-website/
    └── task-b-genai/
```

Jika repository tim sudah memiliki folder Gen AI tersendiri, jangan memindahkan kode produksi Gen AI ke `data-science/task-b-genai/`. Folder Task B di sini adalah sisi Data Science: dataset, analisis, validasi, baseline evaluasi, dan handover.

Pastikan file data sintetis diberi label sintetis. Jangan commit rahasia, token API, password, atau data pribadi pelanggan.
