# Task Management System API (Python Version)

Layanan backend untuk mengelola manajemen tugas yang dibangun menggunakan Python dan FastAPI. Proyek ini mengimplementasikan validasi otomatis, penanganan error (400/404), penyaringan data (filtering), pengurutan (sorting), serta pengujian unit (*unit testing*).

## Keunggulan Desain
- **FastAPI Engine:** Memanfaatkan framework modern Python yang sangat cepat dan otomatis memvalidasi tipe data menggunakan Pydantic.
- **Interactive Documentation (Swagger):** API ini otomatis menyediakan halaman dokumentasi interaktif tanpa setup tambahan.
- **In-Memory Storage:** Menggunakan struktur data list bawaan Python untuk menyimpan tugas, menyederhanakan jalannya pengujian lokal tanpa dependensi database eksternal.

## Cara Menjalankan Proyek Secara Lokal

1. **Pastikan Python 3.9+ sudah terinstall di komputermu.**
2. **Install library yang dibutuhkan:**
   ```bash
   pip install fastapi uvicorn pytest httpx
   ```
3. **Jalankan aplikasi backend:**
   ```bash
   uvicorn main:app --reload
   ```
   Server akan berjalan lancar di `http://127.0.0.1:8000`.

4. **Buka Dokumentasi Swagger Otomatis:**
   Akses `http://127.0.0` di browser kamu untuk mencoba langsung endpoint API yang telah dibuat.

5. **Jalankan Unit Testing Otomatis:**
   ```bash
   pytest
   ```
