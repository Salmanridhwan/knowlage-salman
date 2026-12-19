---
project: aquasmartponik
tipe: panduan
status: aktif
tanggal: 2026-12-15
---

# AquSmartPonik

Dashboard smart aquaponics berbasis IoT dan AI.

## Keadaan nyata di laptop

Tidak ada folder source code aplikasi yang ditemukan di `C:\Salman`. Yang ada adalah dokumen rancangan, arsip zip di `KULIAH\Archive`, dan basis data MySQL Laragon bernama `aqusmartponik`.

Berkas rancangan yang nyata: `AquaSmartPonik_ERD.drawio`, `AquaSmartPonik_ERD_Mermaid.mmd` (gaya Chen), `aqusmartponik_schema.dbml`, laporan `AquSmartPonik Week 7 (Final & Logos).pdf` dan versi pptx, `aqusmartponik.pdf`, serta `Archive/aqusmartponik.zip`.

Penting membedakan dua hal: rancangan DBML berisi 15 tabel, sedangkan basis data yang benar-benar ada berisi 24 tabel karena sudah ditambah tabel bawaan Laravel.

Kalau nanti aplikasinya dibangun, catatan ini perlu diperbarui dengan lokasi kode.

**Pembaruan 2026-11-26 (Claude Code):** kode aplikasi ada di GitHub `Salmanridhwan/admin_aqusmartponik` (privat, Laravel 12 + MySQL + firmware ESP32 di `arduino_sensor/`), di-clone ke `~/Projects/Aplikasi/aqusmartponik`. Jalankan dengan `docker compose -f docker-compose.local.yml up -d` (berkas lokal, belum dilacak git), buka http://localhost:8010, akun demo `admin@aqusmartponik.com`. Produksi `aqusmartponik.kolab.top` error 500 per 2026-11-26.

## Standar tampilan

- Tema emerald
- Ikon memakai Bootstrap Icons (`bi-*`), bukan emoji
- Kartu putih `#fff` dengan border `#e2e8f0`
- Kartu statistik tanpa efek hover, tapi bisa diklik untuk drill-down
- Backend diprioritaskan sebelum poles UI

## Catatan turunan

- [[Skema Data AquSmartPonik]] isi 24 tabel dan arti susunannya

## Judul karya dan video lomba AISINDO (2026-11-26 s.d. 27, Claude Code)

- Judul: **AquSmartPonik: Ekosistem Smart Aquaponik Berbasis IoT dan AI untuk Mewujudkan Ketahanan Pangan Urban yang Presisi dan Berkelanjutan**. Ini tugas akhir pemilik. Tim JagoAI: Salman Ridhwan Qomarudin dan Afrisya Dwiky Mauliddinka.
- Video final `~/Projects/Video/video-remotion/out/aqusmartponik/AquSmartPonik-JagoAI.mp4` (3:00, 1080p, tema terang, VO rekaman pemilik v3). Cara kerja dan jebakan render di [[Video Remotion AISINDO]].
- Abstrak ±250 kata sudah dibuat. Saran topik: Transformasi Digital / Proses Bisnis.
- Jebakan aplikasi: seeder memakai kode modul `ph_sensor/temp_sensor/...` sedangkan logger dan UI mengharapkan `ph/temperature/tds/humidity/flow_rate/water_level`, jadi perangkat hasil seed hanya mencatat ketinggian air. Kontrol katup manual dimatikan (`<fieldset disabled>`). "AI AquaMate" masih pesan ambang batas, belum ada model ML, dan kirim WhatsApp masih TODO.

## Tugas Akhir & Buku TA (2026-12-15)

- Judul TA resmi Salman: **AquSmartPonik (Modul Admin & Dashboard): Platform Manajemen, Analitik, dan Monitoring Smart Aquaponics Berbasis IoT dan AI**.
- Sumber buku TA di SharePoint Telkom University (`Buku_salman.docx`): `https://telkomuniversityofficial-my.sharepoint.com/:w:/g/personal/salmanridhwan_student_telkomuniversity_ac_id/cQoBUef-RzmBQI1-KTKbuuXbEgUD0wxmJtKGY52bQ6N6XcqMhw`
- Status buku per 2026-12-15 (terakhir diubah 2026-10-23, revisi 1583, 29,2 MB, 17.437 kata, 37 tabel, 104 gambar/diagram): Bab 1 sampai Bab 5, Daftar Pustaka (14 referensi), dan Lampiran bukti 29 test case Katalon Studio sudah terisi lengkap.
- Temuan yang perlu dirapikan di buku:
  1. Cover masih bertuliskan judul lama dan label `PROYEK SISTEM INFORMASI` (Semester Genap 2025/2026), belum diubah ke judul TA resmi dan format Buku Tugas Akhir.
  2. Bagian awal belum memiliki Lembar Pengesahan, Lembar Pernyataan Orisinalitas, dan Kata Pengantar.
  3. `DAFTAR ISI` kosong karena field TOC belum diperbarui di Word.
  4. Typo judul subbab 3.1: `Arsitektur Sistem Analisis Kebutuhan Sistem`.
  5. Inkonsistensi dengan kode di repo `~/Projects/Aplikasi/aqusmartponik`: Kesimpulan menyebut Laravel 10.x padahal `composer.json` memakai Laravel 12 (`^12.0`), Abstrak dan Kesimpulan mengklaim AI AquaMate berbasis RAG di antarmuka chat padahal di modul admin saat ini baru berupa konfigurasi ambang batas (`/thresholds`), serta Bab 4 dan Lampiran menguji Valve Control manual padahal form di `resources/views/valve-control/index.blade.php` sedang berstatus `<fieldset disabled>`.
  6. Gaya naskah masih memuat 3 em dash dan 4 titik koma.

## Langkah berikutnya

- Menyelaraskan buku TA `Buku_salman.docx` dengan judul TA resmi serta kondisi kode aktual (cover, lembar pengesahan/pernyataan/kata pengantar, update Daftar Isi, perbaikan typo heading 3.1, sinkronisasi klaim Laravel 12 / AI AquaMate / Valve Control, serta pembersihan em dash dan titik koma).
- Memperbaiki bug di repo `~/Projects/Aplikasi/aqusmartponik` (kode sensor di `AquSmartSeeder.php`, status `<fieldset disabled>` pada kontrol katup manual, dan pengecekan error 500 produksi `aqusmartponik.kolab.top`).

## Terkait

[[Skema Data AquSmartPonik]] · [[0-INDEX]]
