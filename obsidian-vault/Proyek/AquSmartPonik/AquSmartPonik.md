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

## Standar tampilan

- Tema emerald
- Ikon memakai Bootstrap Icons (`bi-*`), bukan emoji
- Kartu putih `#fff` dengan border `#e2e8f0`
- Kartu statistik tanpa efek hover, tapi bisa diklik untuk drill-down
- Backend diprioritaskan sebelum poles UI

## Catatan turunan

- [[Skema Data AquSmartPonik]] isi 24 tabel dan arti susunannya

## Langkah berikutnya

- Menentukan apakah aplikasi akan dibangun atau cukup dokumen rancangan
