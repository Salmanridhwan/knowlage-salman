---
project: magang
tipe: panduan
status: aktif
tanggal: 2026-11-03
---

# Standup Magang 3 Portal

Standup dan laporan harian magang Ko+Lab (Startup Research Alliance, periode 06 Juli 2026 - 25 Juni 2027) diisi ke tiga portal secara otomatis oleh Hermes setiap Senin-Jumat jam 23:59 WIB. Salman tidak mengisi manual lagi.

## Cron yang menjalankan

- Job Hermes `73d272834af5` (Linux, sejak 21 Nov 2026) - "Standup 3 portal: absen + Talentern + tormonitor (23:59, auto-tambal)", schedule weekdays 23:59 WIB. Job lama di Windows `b6e6549dd78a` sudah dihapus.
  - Skrip: `~/.hermes/scripts/standup-content.py`, `standup-db.py`, `standup-voice.py`; Jurnal dibaca dari `~/Documents/Obsidian Vault/Jurnal`.
  - Delivery: `local` (Telegram belum dikonfigurasi di Linux; isi laporan muncul di riwayat cron, bukan chat Telegram).
- Ranting konteks: job `e993fdc0da02` (Distilasi sesi ke Jurnal vault, 21:00) - jadi malam standup selalu punya bahan tulis.
- Skill prosedur: `work-report-filing`, kontrak teknis tiap portal di `references/portals.md` (endpoint, selector, teknik login, jebakan). Skill itu yang dibaca job sebelum eksekusi.

## Tiga portal

Host yang benar: hanya absen yang di `kolab.top`. Dugaan `talenter.kolab.top` dan `tormonitor.kolab.top` salah (DNS gagal, `chrome-error` dicek 03 Nov) - Talentern = `talentern.telkomuniversity.ac.id`, tormonitor = `tormonitor.d3si.top`.

1. **absen.kolab.top** - Laporan Harian magang. Endpoint `?ajax=get_rekap` (cek isi + kalender kerja) dan `?ajax=save_daily_report {date, content}`. Gate wajib pakai `get_rekap -> daily_report.has_content`; `get_missing_daily_reports` MENIPU (tidak menampilkan row yang isinya kosong), `get_daily_report_detail` admin-only. Halaman depannya publik tanpa login ("SPBW.PRO - Sistem Presensi Wajah V2.0") dan menampilkan blok "Pegawai Yang Belum Isi Laporan Harian" yang disebut real-time - bisa dipakai sebagai sinyal silang, tapi isinya belum diverifikasi dari sisi non-login.
2. **talentern.telkomuniversity.ac.id** - Logbook Mahasiswa `/kegiatan-saya/logbook`, struktur per minggu (Senin-Jumat). Isi harian `POST .../logbook/create-logbook-daily/<uuid>`, kartu minggu baru `POST .../logbook/create-logbook`, hari libur `.../change-logbook-type {type:'libur'}`, ajukan ke pembimbing `.../apply-logbook/<uuid>`. Penanda hari kosong = tombol "Buat Laporan Harian"; label "Hari Libur" ada di setiap hari, jangan dipakai untuk menilai libur.
3. **tormonitor.d3si.top** - Scrum Daily Standup di board "JagoAI Magang #1" (`b_v58adhxfb`). API JSON bersih: `POST /api/auth/login`, `GET /api/scrum/data?boardId=`, `POST /api/scrum/standup/save` `{id, boardId, userId, userName, date, todayTask, yesterdayObstacle}`. Standup terikat board, dan hanya board itu yang dipakai Salman untuk standup (board "JagoFarm Magang #1" dan "AquSmartPonik" tidak pernah).

## Gaya isi (revisi 3 November 2026 - sebelumnya teknis, sekarang santai)

Isi standup ditulis seperti Salman ngetik sendiri sebelum ada mesin. Aturan ini yang jalan mulai job 03 Nov 23:59.

- Bentuknya baris pendek huruf kecil, proyek dipisah koma: `bumd, jamy, e-book` atau `autocashier latih produk baru`. Daftar bernomor `1. 2.` hanya kalau hari itu memang beberapa proyek yang perlu dipisah. Target ~80 karakter, maksimal 150. Tidak ada label `Selesai:`/`Kendala:`/`Rencana:`, tidak ada `|`, tidak ada titik di akhir.
- Yang dibuang: hash commit (`e583358`, `33e6063`), angka rasio dan hasil test (`test 290/0`, `28/28`, `38 tool`, `68 halaman`), nama endpoint/field/API/DOM/selector (`execute_luau`, `usageHistory`, `API key RAG`), port dan IP (`3005`, `192.168.100.185:3310`, `postgres 5434`), kode tiket (`F-01..F-09`), narasi `build`/`redeploy`/`audit repo`/`katalog MCP`, dan pasif baku (`dikonsolidasi`, `diverifikasi`, `diendapkan`). Ganti dengan kata yang dipakai Salman: `benerin`, `ngulik`, `nambahin`, `bikin`, `latih`, `lanjut`, `bantu`, `urus`, `naik produksi`, `dimatiin`.
- Faktanya tetap harus benar dan lengkap. Yang dibuang cuma jargonnya, bukan pekerjaannya.
- Contoh nyata (02 Nov): sebelum `1. bumd: QA putaran F, laporan handoff F-01..F-09, verifikasi e583358 (test 290/0), redeploy produksi / 2. jamy: 4 fitur auto-nilai AI, katalog MCP 38 tool, halaman Panduan MCP; belum commit / 3. Duitku: kontrak JagoAI Pay ditetapkan final, diendapkan dulu` (252 karakter) sesudah `bumd QA dan udah naik produksi, jamy nambah auto nilai AI, Duitku kontrak JagoAI Pay kelar` (73 karakter).
- Talentern: prefiks proyek dilepas jadi `<kerja> (<proyek>)`.
- tormonitor: penanda `[Yesterday]` dan `[Today]` tetap ada karena itu format portalnya, isi tiap barisnya ikut gaya santai. `yesterdayObstacle` hanya dari bukti gagal dan ditulis manusiawi - `server jamy belum bisa nyala`, bukan `server jamy tidak bisa jalan (postgres 5434 mati), SQL panel belum diuji nyata; mirror 192.168.100.185:3310 tidak terjangkau`. Tidak ada bukti gagal -> kosong.
- Kosa kata Salman: `bumd` (lihat [[Aiones Boards]]), `e-book` (lihat [[Ebook Gemini]]), `jamy`, `aiones-app`, `autocashier`, `CodeBuddy`, `Duitku`, `JagoAISchool`, `poster`, `Hermes`, `GrowACrabsForWar`, `pabw` (lihat [[PABW]]).
- Yang tidak pernah diotomasi: presensi wajah/GPS/clock-in di absen, survey wajib dan form penilaian di Talentern, approval, serta data pribadi.

### Bukti gaya (dipakai buat memutuskan)

82 entri absen dibaca ulang per 03 Nov (`cache/voice-absen.json`): 71 entri tulisan tangan Salman 07 Juli - 15 Oktober median **26 karakter**, 0% istilah teknis, 76% diawali huruf kecil, 32% kata kerja santai (`bantu` 17x, `benerin`, `ngulik`, `nambahin`, `latih`, `lanjut`, `sampe`), contoh aslinya `jamy`, `odoo`, `bumd, e-book`, `bestari (cctv error)`. 11 entri mesin 16 Oktober - 02 November median **199 karakter** (7.6x lebih panjang), 82% teknis, 0% kata santai, 0/11 diawali huruf kecil. Kata tersering versi Salman: `jamy` 32x, `autocashier` 23x, `bestari` 23x, `bantu` 17x. Entri teknis 16 Okt - 02 Nov tadinya dibiarkan, lalu atas permintaan Salman ditulis ulang semua pada 3 November (lihat bagian Rombakan di bawah).

Aturan gaya dipegang satu tempat saja: `~/.hermes/scripts/standup-voice.py` (tanpa LLM, ikut terinjeksi tiap job jalan). Gaya berubah -> edit skrip itu, bukan prompt job 10.700 karakternya.

## Rombakan entri teknis (3 November 2026)

Salman minta: "ganti dulu semua standup yang terlalu teknis dan tidak patuh". Sasaran = 12 hari kerja bergaya mesin, 16 Oktober - 02 November, di tiga portal. Isi diubah gaya saja; setiap pekerjaan yang ada di teks lama tetap disebut, angka teknis/hashed/tiket dibuang. Draft diverifikasi offline (`cache/standup-rewrite-draft.json` = teks baru, `cache/rewrite-originals.json` = teks lama) sebelum dikirim.

| Portal | Hasil | Catatan |
|---|---|---|
| absen | **12/12** ditulis ulang, dibaca ulang identik | `save_daily_report` boleh menimpa baris berstatus `pending`; median panjang turun 199 -> 90 karakter |
| tormonitor | **12/12** ditulis ulang, total tetap 83, nol duplikat | portal tidak punya jalur edit: `standup/save` dengan id lama = HTTP 500. Cara yang jalan = hapus lalu buat lagi dengan id `ds_bf<tanggal>` dan `date` asli |
| Talentern | **1/12** (02 Nov saja) | `create-logbook-daily` menolak hari terisi (400); edit lewat `update-logbook-daily/<dataId>`, tapi pensil `data-id` hanya dirender untuk minggu "Belum diajukan". Minggu 15/16/17 (16 Okt - 30 Okt) sudah ter-apply "Belum disetujui" -> terkunci, dan tidak ada rute pembatalan pengajuan di bundle. 11 hari itu tidak bisa diubah dari sisi mahasiswa |

Konsekuensi yang perlu diingat: kalau nanti minggu 26-30 Okt dibuka lagi oleh admin/pembimbing (atau disetujui ulang), teks lama tetap yang terlihat. Rombakan berikutnya sebaiknya cuma untuk hari yang kartunya belum diajukan.

## Peta nama proyek yang dipakai bot (diverifikasi 3 November 2026)

Nama di kolom kiri adalah label yang dikeluarkan `scripts/standup-content.py` (variabel `PROYEK`, 17 nama) saat membaca Jurnal. Kolom kanan = catatan vault yang menjelaskan proyek itu. 15 dari 17 punya catatan; 2 nama tidak punya, jadi jangan kaget kalau isinya cuma nama tanpa rujukan.

| Nama di standup | Catatan vault | Keterangan |
|---|---|---|
| `bumd` | [[Aiones Boards]] | dashboard BUMD, repo `PROJEK/aiones-boards` |
| `jamy` | [[JagoAI Academy]] | repo `PROJEK/JagoAISchool`, dulu bernama "JagoAISchool" |
| `e-book` | [[Ebook Gemini]] | repo `PROJEK/Ebook-Gemini` |
| `pabw` | [[PABW]] | modul praktikum |
| `IYC` | [[IYC 2026]] | esai + lomba |
| `poster` | [[IYC 2026]] [[Peta Folder IYC]] | poster = aset IYC/Canva |
| `Duitku` | [[Kas Payment Service]] [[Risiko Pembekuan Duitku]] | JagoAI Pay |
| `CodeBuddy` | [[Kuota cbai]] | penanda `cbai`, buddy-proxy |
| `Qoder` | [[Autoclaim Qoder]] | 9router, autoclaim credits |
| `Kroombox` | [[Panel Kroombox]] | deployment panel |
| `AquSmartPonik` | [[AquSmartPonik]] | |
| `GrowACrabsForWar` | [[GrowACrabsForWar]] | Roblox |
| `jagoai-virtual` | [[jagoai-virtual]] | kantor virtual agent |
| `Hermes` | [[Hermes]] [[Bundle Pengetahuan Hermes]] | alat, bukan proyek |
| `aiones-app` | (belum ada) | RAG aiones.app - sering tertukar dibaca sebagai `bumd` |
| `autocashier` | (belum ada) | pekerjaan Juli-Oktober, catatan vaultnya belum pernah dibuat |
| `hygiene` | (belum ada) | bersih-bersih mesin/AdBlock, bukan proyek |

Cara nambah proyek baru biar nyambung: bikin catatan jangkar di `Proyek/<Nama>/<Nama>.md` (ada skrip `scripts/buat-catatan-proyek.py`), masukkan namanya ke `PROYEK` di `standup-content.py` PALING AWAL sebelum kata generik, lalu taruh di tabel ini.

## Aturan otonom

- Sumber isi = bukti nyata tanggal itu saja: `Jurnal/<YYYY-MM-DD>.md`, DB sesi Hermes, ringkasan distilasi 21:00. Tanpa bukti -> laporkan "tanpa sumber" dan biarkan bolong; dilarang mengarang, termasuk mengarang kendala.
- Tidak menimpa entri yang sudah terisi; idempoten lewat id standup `ds_bf<YYYYMMDD>` dan cek dulu sebelum kirim.
- Auto-tambal: tiap malam job memeriksa hingga 14 hari kerja terakhir yang masih kosong (kalender resmi = `get_rekap`: `is_working_day` dan bukan akhir pekan/libur nasional/sebelum pendaftaran), terlama dulu. Ini menutup hari yang bolong karena mesin mati.
- Libur nasional: tidak mengirim standup, tapi sel Talentern-nya ditandai Hari Libur agar minggu bisa penuh.
- Minggu Talentern otomatis diajukan ke pembimbing setelah Senin-Jumat penuh; belum penuh -> biarkan "Belum diajukan".
- Laporan bulanan absen otomatis `submit:true` pada hari kerja terakhir bulan, lalu diverifikasi statusnya "belum di approve". Bentuknya tetap prosa terstruktur, tapi daftar larangan kosakata yang sama berlaku (tanpa hash commit, rasio, jumlah halaman/baris, nama endpoint/field, `RAG`, `widget`); Oktober sudah diselaraskan 3 Nov dan Juli (`approved`, tulisan tangan sendiri) tidak diubah. Menimpa laporan berstatus "belum di approve" tidak mengeluarkan dari antrean selama `submit:true` dipakai.
- SKIP-LIST dua lapis: `cache/standup-skip.txt` (satu tanggal ISO per baris) dibaca `standup-voice.py` -> mencetak blok "DILARANG DIISI" paling depan tiap tick, DAN dibaca `standup-content.py` -> menolak menghasilkan teks (`status: skip_list`) sehingga job tidak punya bahan untuk ditulis. Penolakan composer hanya untuk `--date` yang diminta eksplisit, biar agregat `--month` tidak ikut keblokir. 03 November 2026 ada di daftar karena Salman minta hari ini dikosongkan (verifikasi: `get_rekap` 2026-11-03 `has_content:false`); hapus barisnya kalau boleh diisi lagi.
- Pengecualian proyek non-magang (sejak 19 Des 2026): aktivitas **SEMA Rewards** (termasuk campaign Desember Jani, Semar Nusantara, TRIO M1, Gangstar Mirage City, ULT Faceless/Creator, SEMA Threads, Quest Natal, dan akun terkait) tetap dicatat di Obsidian Vault sebagai informasi, tetapi disaring keluar otomatis oleh `EXCLUDED_RE` di `standup-content.py` dan `standup-db.py` serta dilarang eksplisit di `standup-voice.py` agar tidak pernah masuk ke daily standup maupun laporan bulanan di `absen.kolab.top`, Talentern, dan `tormonitor`.

## Status per 3 November 2026

Patokan kalender kerja resmi: 83 hari kerja 07 Juli - 02 November 2026. Run job `b6e6549dd78a` 03 Nov 00:08 (`last_status: ok`) menutup 02 November, tidak ada hari kerja lampau yang bolong, tidak ada tanggal "tanpa sumber", tidak ada login yang terblokir.

- absen: 83/83 terisi. Entri 02 Nov masih id 4865 dengan status `pending` tapi teksnya sudah versi santai 90 karakter (sebelumnya 252). 03 November sengaja KOSONG (SKIP-LIST). Laporan bulanan: Juli `approved`, Agustus/September/Oktober `belum di approve`. **Oktober diselaraskan 3 November** (id 96, 511 -> 548 karakter, 5 prestasi + 2 kendala): versi lama hasil mesin penuh `commit d329827`, `28/28`, `668 baris`, `usageHistory`, `API key RAG`, `shim lokal`, `widget`, plus cacat tempelan "Bab 8Workspace: Kerja Sehari-hari". Sekarang pakai prosa sederhana tanpa jargon, dan 9 label proyek dari 12 harian Oktober semuanya disebut. Agustus & September sudah bersih, tidak diubah. Juli tidak disentuh karena `approved` dan memang tulisan tangan sendiri. Laporan November baru dikirim otomatis pada 30 Nov (hari kerja terakhir bulan).
- Talentern: minggu ke-18 (02-06 Nov) = 1 terisi / 4 kosong, teks 02 Nov sudah versi santai ("QA dan naik produksi (bumd), nambah auto nilai AI (jamy), kontrak JagoAI Pay kelar (Duitku)", emoticon 4). Sengaja **belum diajukan** ke pembimbing (aturan: hanya diajukan kalau Senin-Jumat penuh). Minggu ke-17 (26-30 Okt) "Belum disetujui" = sudah antre approval, jangan diajukan ulang; isinya masih gaya lama dan tidak bisa diubah. 17 Agustus dan 25 Agustus tetap Hari Libur; Kelengkapan Logbook 32% karena denominatornya satu tahun periode magang.
- tormonitor: 83 tanggal unik standup, nol duplikat. Entri 02 Nov id `ds_bf20261102` (17:00 WIB), 228 karakter, `yesterdayObstacle` sekarang "server jamy belum bisa nyala" (sebelumnya log `postgres 5434 mati` + IP mirror 192.168.100.185:3310 — faktanya sama, cuma ditulis manusiawi). 03 November tidak ada entinya.
- Contoh hasil rombak (VARIAN A 02 Nov): dari `1. bumd: QA putaran F, laporan handoff F-01..F-09, verifikasi e583358 (test 290/0), redeploy produksi; 2. jamy: 4 fitur auto-nilai AI, katalog MCP 38 tool...` menjadi `bumd QA dan udah naik produksi, jamy nambah auto nilai AI, Duitku kontrak JagoAI Pay kelar`.

## Status per 25 November 2026

- Job juga bisa jalan di luar jadwal 23:59: 25 Nov ada run siang 13:35-13:44 yang menambal hari bolong (24 Nov) di tiga portal sekaligus.
- absen: November **17/18** hari kerja terisi sampai 25 Nov, satu-satunya kosong = 25 Nov (menunggu tick 23:59). 24 Nov ditambal run siang: id `5465`, `autocashier dokumen spesifikasi, bikin 2 tema omarchy, cek crash roblox` (71 karakter), status tetap `pending`. Oktober 22/22, tidak ada bolong.
- Talentern: minggu ke-21 (23-27 Nov) `a34ba7df-c35c-4655-a57e-0198f2809b11`, 2/5 terisi (23 dan 24 Nov), badge `Belum diajukan`. Minggu ke-18/19/20 (02-20 Nov) sudah 5/5 penuh dan terkirim (`a3205d7e-...`, `a3338404-...`, `a33e2737-...`).
- tormonitor: **99 standup / 99 tanggal unik**, nol duplikat; entri terakhir `ds_bf20261124` (`[Yesterday]` 23 Nov + `[Today]` 24 Nov).
- Teknis: `GET /kegiatan-saya/logbook?section=get_logbook_week&filter=<senin>` WAJIB header `X-Requested-With: XMLHttpRequest` - tanpa header jawabannya HTML halaman penuh ±63 KB sehingga `r.json()` gagal (gejala: hasil `cdp` kosong `{}`, mudah salah dibaca sebagai "tidak ada minggu"). Sebaliknya `logbook/detail/<uuid>` harus diambil TANPA header itu. Banyak minggu bisa diaudit murah tanpa `goto_url`: ambil HTML detail, lalu `new DOMParser().parseFromString(html,'text/html')` dan query `#container-logbook-daily > div` (tombol `[data-date]` = hari masih kosong).
- Kalau run datang sebelum hari berjalan punya jejak, tanggal itu dilaporkan "tanpa sumber" dan dibiarkan kosong; tick 23:59 yang mengisi.

## Terkait

[[Hermes]] - cermin memory agent
[[Konvensi Kerja]] - aturan lintas proyek
[[Peta Pengetahuan]] - cara vault ini dibaca Hermes
[[Aiones Boards]] [[Ebook Gemini]] [[PABW]] [[GrowACrabsForWar]]
