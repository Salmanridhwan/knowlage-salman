# Peta 12 Modul PABW — Daftar Lengkap Materi

Sumber: LMS Praklabs, menu Manajemen Modul (tampilan asprak), per 2026-09-20.
Semua modul berstatus `locked` saat daftar ini diambil.

Total: **12 modul / 66 materi** (+ Modul 0 Running Modul yang tidak ada di Praklabs,
sehingga total pertemuan = 13).

## Keterhubungan antar modul (WAJIB)

Judul materi di bawah adalah **kerangka isi**, bukan 12 latihan lepas. Sesuai arahan user,
satu **proyek induk — Sistem Inventaris Barang (gudang/toko)** — dipakai dari Modul 1 sampai
Modul 12 dan tiap modul menambah lapisan:

- M1–M2  lingkungan proyek disiapkan (struktur MVC native, lalu dipetakan ke Laravel)
- M3–M5  proyek yang sama diisi CRUD + validasi + relasi + auth
- M6–M7  proyek yang sama diekspos jadi REST API lalu diuji & dipantau
- M8     modul transisi: proyek dipindah ke Node.js (jelaskan migrasinya, jangan mulai nol)
- M9–M10 API Node.js + JWT untuk data yang sama
- M11–M12 deploy + frontend yang meng-consume API proyek tersebut

Kolom "Usulan output praktikum" di tiap modul di bawah harus dijalankan di atas proyek
induk yang sama, memakai nama database/tabel/folder yang konsisten.

---

## Modul 1 — PHP OOP dan Implementasi MVC
*Deskripsi: Pengantar PHP OOP, Implementasi MVC dengan PHP, Membuat struktur MVC, Routing sederhana, Controller & View dasar, Model dan koneksi database*

1. Fondasi PHP OOP (Object-Oriented Programming)
2. Pengenalan & Alur Kerja Konsep MVC
3. Pembuatan Struktur Direktori & Arsitektur MVC
4. Mekanisme Routing Sederhana & Parsing URL
5. Controller & Render View Dinamis
6. Model, Koneksi Database (PDO), & Operasi Data

Usulan output praktikum: MVC mini tanpa framework (folder `app/`, `public/index.php`, router, 1 controller + 1 model PDO).

---

## Modul 2 — Memulai dengan Laravel
*Deskripsi: Laravel Setup & Project Structure, Instalasi Laravel, Struktur direktori, Konfigurasi environment (.env), Artisan CLI dasar*

1. Transisi Native MVC ke Framework & System Prerequisites
2. Workflow Instalasi Laravel di Environment Lab
3. Bedah Arsitektur & Pemetaan Direktori (MVC Mapping)
4. Manajemen Environment (.env) & Security Base
5. Artisan CLI Dasar & Code Generators
6. Eksekusi Interaktif (Tinker) & Alur Kerja Request-Response

Usulan output praktikum: proyek Laravel baru jalan di `localhost`, `.env` terkonfigurasi, eksplorasi Tinker + mapping direktori vs MVC native M1.

---

## Modul 3 — Laravel: Eloquent ORM dan Blade
*Deskripsi: Eloquent ORM, Create & Read data, Query builder dasar, Menampilkan data ke Blade*

1. Konsep Dasar & Konfigurasi Eloquent ORM
2. Operasi Read Data Menggunakan Eloquent
3. Operasi Create Data & Mass Assignment
4. Query Builder Dasar: Filtering & Sorting
5. Query Builder Dasar: Agregasi & Join
6. Passing & Menampilkan Data ke Blade Template

Usulan output praktikum: halaman daftar + tambah data dengan Blade, data dari Eloquent, lengkap filter/sort.

---

## Modul 4 — Pengelolaan Data di Laravel
*Deskripsi: Update & Delete data, Validasi form, Relasi Eloquent, Flash message*

1. Validasi Form
2. Update Data
3. Delete Data
4. Flash Message
5. Jenis & Implementasi Relasi Eloquent
6. Pengenalan Relasi Eloquent

Usulan output praktikum: CRUD penuh + validasi + relasi one-to-many + flash message.
Catatan: urutan materi 5 dan 6 di LMS terbalik (jenis/implementasi disebut sebelum pengenalan) — konfirmasi ke user apakah urutan ini memang disengaja.

---

## Modul 5 — Laravel Login & Authentication dan Dashboard
*Deskripsi: Laravel Breeze, Login & register, Middleware auth, Dashboard sederhana*

1. Pengenalan Autentikasi dan Starter Kit Laravel Breeze
2. Instalasi dan Konfigurasi Laravel Breeze
3. Mekanisme Registrasi dan Login (Authentication Flow)
4. Proteksi Sistem Menggunakan Middleware auth
5. Perancangan Dashboard Sederhana Pasca-Login
6. Proses Logout dan Pengelolaan Siklus Pengguna

Usulan output praktikum: auth Breeze jalan, route terproteksi, dashboard ringkas dengan data user.

---

## Modul 6 — Membangun REST API dengan Laravel
*Deskripsi: Laravel REST API, Membuat API endpoint, Resource controller, Postman testing, API response format*

1. Pengantar Arsitektur REST API dan Format JSON
2. Konfigurasi Routing dan Desain API Endpoint
3. Implementasi API Resource Controller
4. Standardisasi API Response dan HTTP Status Codes
5. Pengujian API Menggunakan Postman
6. Praktik Integrasi CRUD melalui REST API

Usulan output praktikum: API CRUD resource + koleksi Postman + format response konsisten (bukan dump default Laravel tanpa penjelasan).

---

## Modul 7 — Laravel Testing dengan AI
*Deskripsi: Pengujian Aplikasi di Laravel dengan AI untuk PHPUnit dasar, Feature testing, Testing API endpoint, Debugging dengan Laravel Telescope*

1. Pengantar Automated Testing & Konfigurasi PHPUnit
2. Integrasi Artificial Intelligence (AI) dalam Penulisan Test Case
3. Feature Testing: Pengujian REST API Endpoints
4. Eksekusi Pengujian & AI untuk Analisis Error (Debugging)
5. Profiling & Pemantauan Aplikasi dengan Laravel Telescope

Usulan output praktikum: suite test jalan (`php artisan test`) + Telescope terpasang.
Catatan: materi 2 menyebut "AI" — sepakati dulu AI tool mana yang legal & gratis untuk praktikan.

---

## Modul 8 — Mengenal Node JS dan Custom Middleware
*Deskripsi: Pengantar NodeJS, Custom middleware, Koneksi MySQL, Query data, Error handling middleware*

1. Pengantar & Fundamental Node.js
2. Implementasi Custom Middleware
3. Koneksi & Integrasi MySQL
4. Operasi Query Data (CRUD) & Keamanan
5. Centralized Error Handling Middleware

Usulan output praktikum: server Express + middleware sendiri + koneksi MySQL + CRUD aman dari SQL injection.

---

## Modul 9 — Membangun REST API dengan NodeJS
*Deskripsi: REST API CRUD, Validasi input, Testing API dengan Postman, Dokumentasi API*

1. Konsep Dasar & Struktur Endpoint REST API
2. Implementasi Operasi CRUD (Create, Read, Update, Delete)
3. Validasi Input & Penanganan Error (Error Handling)
4. Pengujian (Testing) API dengan Postman
5. Dokumentasi API (API Documentation)

Usulan output praktikum: REST API lengkap + validasi + dokumentasi (Postman collection atau Swagger).

---

## Modul 10 — Keamanan REST API di NodeJS
*Deskripsi: JWT Authentication, Generate & verify token, Protected routes, Refresh token*

1. Konsep Dasar JWT (JSON Web Token) Authentication
2. Struktur dan Anatomi JWT
3. Generate & Verify Token (Pembuatan dan Validasi)
4. Protected Routes (Rute Terproteksi & Middleware)
5. Refresh Token & Manajemen Sesi

Usulan output praktikum: login JWT end-to-end, protected endpoint, refresh token flow.

---

## Modul 11 — Deployment & Testing API NodeJS
*Deskripsi: Deployment, Environment config, CORS setup, Testing deployed API*

1. Persiapan Deployment & Environment Configuration
2. Konfigurasi Keamanan CORS (Cross-Origin Resource Sharing)
3. Migrasi Database ke Cloud (Production Database)
4. Proses Deployment ke Cloud Platform (PaaS)
5. Pengujian API Deployed & Log Monitoring

Usulan output praktikum: API live di PaaS gratis + DB cloud + CORS benar + smoke test via Postman.

---

## Modul 12 — Frontend Integration NodeJS
*Deskripsi: Full-stack integration, Frontend consume API, Deployment, Final project preparation*

1. Arsitektur Full-Stack & Persiapan Lingkungan Frontend
2. Komunikasi Data (Consume API) & Asynchronous JavaScript
3. Manajemen State Autentikasi & Otorisasi Token (JWT)
4. Integrasi Alur CRUD Terpadu & Penanganan Feedback UI
5. Frontend Deployment & Final Project Preparation

Usulan output praktikum: frontend yang meng-consume API M9–M11 + persiapan final project.
