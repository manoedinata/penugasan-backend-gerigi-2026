# Backend Gerigi 2026

Aplikasi backend berbasis **Flask** untuk mengelola dan menampilkan data penempatan gugus peserta. Aplikasi ini menggunakan **Flask-SQLAlchemy** sebagai ORM (Object-Relational Mapper) untuk berinteraksi dengan database dan **Flask-Migrate** (Alembic) untuk mengelola migrasi skema database. Database yang digunakan adalah **MySQL**.

## Entity Relationship Diagram (ERD)

Berikut adalah struktur diagram entitas untuk aplikasi ini. Karena aplikasi ini difokuskan pada fungsionalitas dasar penempatan, saat ini baru terdapat satu tabel entitas utama yaitu `Peserta`.

```mermaid
erDiagram
    Peserta {
        VARCHAR(20) nrp PK
        VARCHAR(100) nama
        VARCHAR(50) gugus
        VARCHAR(50) region
    }
```

## Persyaratan (Prerequisites)

Pastikan Anda telah menginstal perangkat lunak berikut sebelum menjalankan aplikasi:
- **Python 3.8+**
- **Docker Compose**
- **MySQL Server** (gunakan Docker)
- **Flask**

## Instalasi & Persiapan

1. **Instal pustaka yang dibutuhkan**:
   ```bash
   pip install Flask Flask-SQLAlchemy Flask-Migrate PyMySQL
   ```

2. **Jalankan Migrasi Database**:
   Perintah ini akan membuat tabel secara fisik di dalam database MySQL Anda sesuai dengan definisi model di `app.py`.
   ```bash
   flask db upgrade
   ```

## Menjalankan Aplikasi

Untuk menjalankan server secara lokal dalam mode *debug*, jalankan perintah berikut:
```bash
python app.py
```
Aplikasi akan berjalan dan dapat diakses melalui `http://127.0.0.1:5000/`.

## Dokumentasi API Endpoint

### 1. Cek Koneksi / Root Endpoint
- **URL:** `/`
- **Method:** `GET`
- **Respons:** String sederhana `"Hello, World!"`

### 2. Lihat Semua Peserta
- **URL:** `/gugus`
- **Method:** `GET`
- **Respons Sukses (200):** Array JSON yang berisi seluruh data peserta.

### 3. Cek Gugus Berdasarkan NRP
- **URL:** `/gugus/<nrp>`
- **Method:** `GET`
- **Deskripsi:** Mendapatkan detail peserta (nama, gugus, dan region) berdasarkan nomor NRP yang dimasukkan di URL.
- **Respons Sukses (200):** Objek JSON detail peserta.
  ```json
  {
    "nrp": "5025201001",
    "nama": "John Doe",
    "gugus": "Gugus 1",
    "region": "Region A"
  }
  ```
- **Respons Error (400):** Dikembalikan jika NRP kosong atau format NRP tidak valid (misalnya mengandung huruf).
- **Respons Error (404):** Dikembalikan dengan pesan `"Peserta tidak ditemukan"` jika NRP yang dicari tidak terdaftar di database.