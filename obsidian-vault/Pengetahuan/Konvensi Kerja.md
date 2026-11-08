---
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Konvensi Kerja

Aturan yang berlaku di semua proyek. Catatan ini ditaut dari setiap catatan proyek, jadi perubahannya cukup di satu tempat.

## Alur kerja

1. Buat plan bertahap dulu, simpan ke `C:\Salman\AI Agent\.hermes\plans\`.
2. Pilih opsi paling sederhana. Kalau solusi terasa berlebihan, sederhanakan.
3. Kerjakan per fase, satu per satu.
4. Jangan commit otomatis. Commit hanya file sendiri, jangan `git add -A`.

## Verifikasi

Perbaikan selesai bukan berarti saya sudah memverifikasi. Setelah memperbaiki, laporkan apa yang berubah dan langkah singkat untuk saya cek manual. Jangan menjalankan pengecekan sendiri (browser, puppeteer, skrip uji baru) kecuali saya minta.

Hard refresh wajib setelah perubahan UI.

## Gaya penulisan naskah Indonesia

- Tanpa titik koma, tanpa em dash
- Sitasi ditulis naratif, misalnya "A (2026) dan B (2021)", bukan "(A, 2026; B, 2021)"
- Kalimat pendek, atau pakai koma dan kata sambung

## Larangan

- Jangan mengubah konfigurasi milik Claude Code (`.claude/`), Hermes (`.hermes/`), atau `CLAUDE.md` global
- Setup skill dan mode hanya untuk Buffy
- Jangan `rm -rf` tanpa `ls -a` pada path yang ditulis persis; `C:\Salman\PROYEK` dan `C:\Salman\PROJEK` dua folder berbeda dan keduanya berisi proyek nyata

## Sinkronisasi pengetahuan

Setiap skill, memory, atau knowledge baru disegarkan ke bundle `C:\Salman\AI Agent\hermes-knowledge-export\` dengan `rebuild-bundle.py`.

## Pembagian tempat menyimpan

- Aturan yang berlaku selalu dan larangan: `AGENTS.md` di profil Hermes
- Identitas dan preferensi saya: memory, `MEMORY.md` dan `USER.md`
- Detail proyek, keputusan, temuan: vault ini, `C:\Salman\Vault`
- Prosedur dan langkah kerja berulang: skill

Kalau ragu, detail proyek tidak ditaruh di `AGENTS.md`, karena berkas itu dibaca setiap giliran dan akan membengkak.

## Setiap perubahan dicatat

Perubahan preferensi, path, proyek, atau lingkungan langsung diperbarui di tempatnya masing-masing sesuai pembagian di atas, lalu bundle disegarkan.

## Terkait

[[Peta Pengetahuan]] · [[0-INDEX]]
