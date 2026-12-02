# GitHub Workflow

## 1. Buat repository
Buat repository baru di GitHub, misalnya `abata-ds-task-a`.

## 2. Inisialisasi dan push
Jalankan dari folder root proyek:

```bash
git init
git add .
git commit -m "Initial Data Science Task A project for Abata"
git branch -M main
git remote add origin https://github.com/USERNAME/abata-ds-task-a.git
git push -u origin main
```

Ganti `USERNAME` dengan username GitHub dan sesuaikan URL repository.

## 3. Update setelah revisi
```bash
git add .
git commit -m "Update DS pipeline and dashboard"
git push
```

## 4. File yang sebaiknya tidak di-commit
Jangan commit virtual environment, token, API key, password, atau data pribadi. File `.gitignore` sudah disediakan untuk beberapa pola umum.
