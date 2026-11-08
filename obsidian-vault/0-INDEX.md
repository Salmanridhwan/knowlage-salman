---
tipe: indeks
status: aktif
tanggal: 2026-10-28
---

# 0 INDEX

Vault ini pusat pengetahuan semua pekerjaan yang sedang berjalan. Hermes membaca file yang sama yang saya baca di sini, jadi tidak ada salinan yang perlu disinkronkan.

## Proyek aktif

| Proyek | Fokus | Status |
|---|---|---|
| [[JagoAI Academy]] | LMS dan platform kursus | aktif |
| [[Aiones Boards]] | dashboard BUMD berbasis RAG | aktif |
| [[Ebook Gemini]] | seri 3 ebook AI berbahasa Indonesia | aktif |
| [[IYC 2026]] | esai lomba, tema Agriculture BESTARI | aktif |
| [[PABW]] | modul praktikum 0 sampai 12 | aktif |
| [[AquSmartPonik]] | dashboard aquaponics IoT | aktif |
| [[GrowACrabsForWar]] | game Roblox idle kepiting, gacha, arena | aktif |
| [[Kas Payment Service]] | payment gateway terpusat untuk semua jualan (+ [[Risiko Pembekuan Duitku]], [[Webhook Kontrak]]) | draf |
| [[jagoai-virtual]] | kantor virtual pixel-art berisi agent nyata yang sedang bekerja | draf |

## Pengetahuan lintas proyek

- [[Konvensi Kerja]] aturan yang berlaku di semua proyek
- [[Peta Pengetahuan]] cara vault ini disusun dan cara Hermes membacanya
- [[Perkakas Lokal]] headroom, rtk, Laragon, PHP, email, MCP
- [[Panel Kroombox]] platform deployment, empat akun, gotcha panel
- [[Kuota cbai]] pemantauan kuota akun CodeBuddy
- [[Autoclaim Qoder]] gateway buddy-proxy WSL, 8 akun Qoder impor dari 9router, klaim otomatis 100 Credits/hari
- [[Standar UI]] aturan tampilan lintas proyek
- [[Bundle Pengetahuan Hermes]] sinkronisasi skill dan memory ke semua agent CLI
- [[Roblox di Laptop Ini]] pemulihan klien dan setelan grafis
- [[Standup Magang 3 Portal]] standup magang absen + Talentern + tormonitor terisi otomatis tiap 23:59
- [[Pulihkan Berkas Shadow Copy]] memulihkan folder terhapus lewat VSS, symlink `C:\_vss5` + robocopy

## Jurnal

- [[2026-10-28]] hari pertama vault
- [[2026-11-01]] autoclaim Qoder hidup, impor 4 akun dari 9router, riset Claude for Startups
- [[2026-11-02]] QA Aiones F-01..F-09 + redeploy produksi `e583358`; jamy 4 fitur auto-nilai AI (local) + MCP 38 tool + halaman Panduan MCP; kontrak JagoAI Pay FINAL
- [[2026-11-05]] jamy: area mitra `telkomdigiup` berbasis slug + tema dinamis + menu sidebar per mitra, commit `365c219`; contoh modul DigiUP 25 halaman; Studio OpenPost: halaman hitam paraglide, HTTPS 8443, izin Meta
- [[2026-11-06]] template modul DigiUP v5 lalu v6 (satu bab = tiga isian); Aiones: alur 3 peran Fase 0 commit `14c1113`, Fase 1 permintaan data di working tree, `npm test` 362 lulus
- [[2026-11-07]] Aiones: grup Kinerja & Kepatuhan dihapus (`25d55c7`, `7cd4894`), Admin Instansi dikunci satu instansi (`1c7e021`); jamy: course backend disemai ke produksi `1794045404057053`, insiden `rm -rf C:\Salman\PROYEK` pulih dari shadow copy, e2e dua kelas KasirKu + alur ulasan/ECOL/sertifikat (`466f6c8`)

## Cermin memory

- [[Hermes]] cermin satu arah memory agent ke vault, diperbarui cron tiap 15 menit

## Arsip

Proyek yang selesai dipindah ke `Arsip/`, tidak dihapus.

## Aturan dasar vault

1. Nama file sama dengan judul catatan. Ini yang membuat `[[wikilink]]` tidak ambigu dan mudah dicari Hermes.
2. Fakta yang harus dibaca agent ditulis literal. Jangan simpan pengetahuan di dalam query Dataview, karena Hermes hanya membaca teks.
3. Kredensial tidak pernah masuk vault.
4. Setiap catatan punya frontmatter `project`, `tipe`, `status`, `tanggal`. Tanpa itu catatan tidak bisa disaring.
5. Setiap catatan punya bagian `Terkait` berisi tautan ke catatan proyeknya, supaya backlink terbentuk.

Keadaan 2026-11-04: 61 catatan, 257 wikilink, 0 tautan menggantung, 0 nama kembar, 10.390 baris total.
