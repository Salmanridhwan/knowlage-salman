---
project: aquasmartponik
tipe: panduan
status: aktif
tanggal: 2026-10-28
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

## Langkah berikutnya

- Menentukan apakah aplikasi akan dibangun atau cukup dokumen rancangan
