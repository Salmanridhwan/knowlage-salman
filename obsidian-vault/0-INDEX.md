---
tipe: indeks
status: aktif
tanggal: 2026-10-28
---

# 0 INDEX

Vault ini pusat pengetahuan semua pekerjaan yang sedang berjalan. Hermes membaca file yang sama yang saya baca di sini, jadi tidak ada salinan yang perlu disinkronkan.

## Proyek aktif

| Proyek                  | Fokus                                                                                                                                  | Status |
| ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------- | ------ |
| [[Bot Trading]]         | CariCuan, agent AI trading pusat, jurnal posisi dan kualitas entry, [[Status Bot Trading 2026-12-16]]                                  | native dipasang, frontend/API dideploy 6156d7e, WR belum terbukti |
| [[JagoAI Academy]]      | LMS dan platform kursus                                                                                                                | aktif  |
| [[Aiones Boards]]       | dashboard BUMD berbasis RAG (serah terima Claude Code: [[Serah Terima ke Claude Code]])                                                | aktif  |
| [[Ebook Gemini]]        | seri 3 ebook AI berbahasa Indonesia                                                                                                    | aktif  |
| [[IYC 2026]]            | esai lomba, tema Agriculture BESTARI                                                                                                   | aktif  |
| [[PABW]]                | modul praktikum 0 sampai 12                                                                                                            | aktif  |
| [[AquSmartPonik]]       | dashboard aquaponics IoT                                                                                                               | aktif  |
| [[GrowACrabsForWar]]    | game Roblox idle kepiting, gacha, arena                                                                                                | aktif  |
| [[Kas Payment Service]] | payment gateway terpusat untuk semua jualan (+ [[Risiko Pembekuan Duitku]], [[Webhook Kontrak]])                                       | draf   |
| [[jagoai-virtual]]      | kantor virtual pixel-art berisi agent nyata yang sedang bekerja                                                                        | draf   |
| [[MomotBot]]            | robot pendamping AI meja, firmware ESP32-S3 + cloud + aplikasi, dikembangkan rekan JagoAI                                              | draf   |
| [[AISemut]]             | video Reels IG untuk project AISemut, Remotion + narasi ElevenLabs (serah terima Claude Code: [[Serah Terima AISemut ke Claude Code]]) | aktif  |
| [[PemdiLMS]]            | LMS ASN multi-tenant (clone robbihen/pemdilms), backend di-port dari MySQL ke PostgreSQL                                               | aktif  |
| [[AutoCashier]]         | POS computer vision, hosting Kroombox, video lomba AISINDO 27 Nov                                                                       | aktif  |
| [[Ngolab Get]]          | video lomba AISINDO kedua, smart order F&B berbasis Smart Tag (Remotion)                                                               | aktif  |

## Pengetahuan lintas proyek

- [[Konvensi Kerja]] aturan yang berlaku di semua proyek
- [[Peta Pengetahuan]] cara vault ini disusun dan cara Hermes membacanya
- [[Perkakas Lokal]] headroom, rtk, Laragon, PHP, email, MCP
- [[Panel Kroombox]] platform deployment, empat akun, gotcha panel
- [[Kuota cbai]] pemantauan kuota akun CodeBuddy
- [[Autoclaim Qoder]] gateway buddy-proxy WSL, 8 akun Qoder impor dari 9router, klaim otomatis 100 Credits/hari
- [[Standar UI]] aturan tampilan lintas proyek
- [[Uji E2E UI dan Audit UX]] skill `e2e-ui-ux-audit` + alias `/e2e` `/ux`: alur diuji lewat browser dan tampilan dinilai dari PNG
- [[Bundle Pengetahuan Hermes]] sinkronisasi skill dan memory ke semua agent CLI
- [[Basis Memori Antigravity]] aturan global Antigravity di `~/.gemini/config/GEMINI.md` yang memakai vault ini sebagai basis memori
- [[Roblox di Laptop Ini]] pemulihan klien dan setelan grafis
- [[Standup Magang 3 Portal]] standup magang absen + Talentern + tormonitor terisi otomatis tiap 23:59
- [[Pulihkan Berkas Shadow Copy]] memulihkan folder terhapus lewat VSS, symlink `C:\_vss5` + robocopy
- [[ElevenLabs Suara Indonesia]] narasi bahasa Indonesia: library voice ditolak API di paket free, rekam manual lewat web berhasil
- [[Spotify Adblock Linux]] Spotify native Arch + `spotify-adblock` LD_PRELOAD; config tanpa `allowlist` = SIGABRT di semua proses
- [[Struktur Proyek Linux]] peta `~/Projects/{Aplikasi,Game,Lainnya}` dan aturan nama folder lowercase-kebab-case
- [[Sahabat Tumbuh]] chatbot gizi PKK RW 15: live `chat-sukamenak.kolab.top`, login Google GSI, knowledge stunting
- [[mpv Crash RADV Linux]] crash `mpv` di `libvulkan_radeon.so` (`+0x2fb45a`), `hwdec=auto-safe` memilih decode Vulkan, belum bisa direproduksi
- [[Video Remotion AISINDO]] alur dan jebakan render tiga video lomba AISINDO (naskah dulu, render belakangan, RAM 5 GB)
- [[Shortcut Omarchy]] override di `~/.config/hypr/bindings.lua`: `Super+Shift+W` WhatsApp, `Super+N` Netflix; `wtype` tidak memicu bind
- [[Layout Monitor Omarchy]] `monitor-layout` + menu `Setup > Display Layout`: posisi monitor pakai piksel logis (lebar laptop 1536, bukan 1920)

## Jurnal

- [[2026-10-28]] hari pertama vault
- [[2026-11-01]] autoclaim Qoder hidup, impor 4 akun dari 9router, riset Claude for Startups
- [[2026-11-02]] QA Aiones F-01..F-09 + redeploy produksi `e583358`; jamy 4 fitur auto-nilai AI (local) + MCP 38 tool + halaman Panduan MCP; kontrak JagoAI Pay FINAL
- [[2026-11-05]] jamy: area mitra `telkomdigiup` berbasis slug + tema dinamis + menu sidebar per mitra, commit `365c219`; contoh modul DigiUP 25 halaman; Studio OpenPost: halaman hitam paraglide, HTTPS 8443, izin Meta
- [[2026-11-06]] template modul DigiUP v5 lalu v6 (satu bab = tiga isian); Aiones: alur 3 peran Fase 0 commit `14c1113`, Fase 1 permintaan data di working tree, `npm test` 362 lulus
- [[2026-11-07]] Aiones: grup Kinerja & Kepatuhan dihapus (`25d55c7`, `7cd4894`), Admin Instansi dikunci satu instansi (`1c7e021`); jamy: course backend disemai ke produksi `1794045404057053`, insiden `rm -rf C:\Salman\PROYEK` pulih dari shadow copy, e2e dua kelas KasirKu + alur ulasan/ECOL/sertifikat (`466f6c8`)
- [[2026-11-08]] skill `e2e-ui-ux-audit` + alias `/e2e` `/ux`; PABW skill v4.3.0 + vault dipush ke repo publik `6418e2e`; Aiones E2E superadmin 51/51 dan dua peran 64/64 (`e1cdadf`, `d3105aa`), analisis dokumen otomatis + gerbang chart Template Chart (`087b8db`), 3 wajah chart baru peta/gantt/boxplot (`5b4cf95`); jamy: 1 penilaian menggantung dinilai APPROVED 80, bot tanpa model
- [[2026-11-11]] Aiones: uji 53 pertanyaan asisten chat (68% gagal/kosong, chat tidak menerima konteks kanvas), deck SDM & Kinerja & Target baru, deploy `befed16` live `C_g0Gbjr`; AutoCashier data Rp 988.500 pulih dan terverifikasi
- [[2026-11-16]] jamy: 10 kiriman dinilai dua gelombang (110 baris, 0 NEEDS_GRADING), 4 fitur admin lokal lalu rilis `4e3ba6ae` + label "1 paket" di katalog (`32af849c`); Aiones: insight AI halaman + filter periode commit `ec0972a` dan redeploy `rel_1794810847832_odb59`
- [[2026-11-17]] standup 3 portal mengejar 16 Nov; Sahabat Tumbuh dijalankan & dua kali pull (`917265a`, `a0fd384`); jamy: 4 kiriman dinilai (114 baris, 0 antrean) + tampilan mobile dirilis `564401e` / `rel_1794908693919_voqao`
- [[2026-11-18]] standup 17 Nov terisi 3 portal (absen id 5360, tormonitor 94 entri); AISemut: v4/v5/v6 + cover, serah terima ke Claude Code, ep1-3 versi pemilik dengan Senandika direkam manual, versi gelap `aisemut-lifehack-dark.mp4`
- [[2026-11-24]] Claude Code: GrowACrabsForWar pindah ke Linux + balance skill (`b37c946`, `d368dd6`, `6efa4f0`); PemdiLMS tahap 1 sampai 5 (`bbe7868` s.d. `8e59361`); jamy redesign dashboard pimpinan dan panel admin; PDF ringkasan teknis Aiones Boards
- [[2026-11-25]] PemdiLMS push, alat impor MySQL (`e11ef15`), audit PRD (`3bd3d2d`), poin A dan B; jamy redesign mentoring, kursus, jalur belajar, gradebook, ulasan, sertifikasi B2B, sekolah
- [[2026-11-26]] Claude Code: video AquSmartPonik v1 (Remotion, Tim JagoAI). Sahabat Tumbuh: login desktop diperbaiki (CSP beacon Cloudflare `f4af75d`, area klik GIS `04eebab`); PemdiLMS: audit PRD putaran kedua + login Google (`1505738`, `8289191`); Aiones: riwayat tidak lagi menggeser retrieval + redeploy `d523a92` / `rel_1795664837614_zwmpd`; Roblox Studio dihapus total (±4,5 GB); MapleStory diputuskan di Windows
- [[2026-11-27]] video AquSmartPonik tema terang + VO pemilik, video Ngolab Get dan AutoCashier; jamy peran mitra (celah `/api/mitra-saya`, dashboard 5 grafik); adware itel S23; idle Omarchy
- [[2026-11-28]] diagnosa crash mpv di RADV (`libvulkan_radeon.so+0x2fb45a`, 10 core identik, tidak tereproduksi, bug Mesa bukan Omarchy); standup 3 portal menambal Jumat 27 Nov (absen id 5558, Talentern minggu 21 diajukan, tormonitor `ds_bf20261127`)
- [[2026-11-29]] shortcut Omarchy: `Super+Shift+W` WhatsApp (ganti Omawrite, setelah koreksi dari `Super+W`), `Super+N` Netflix; verifikasi bind hanya lewat `hyprctl dispatch`, `wtype` tidak memicu

- [[2026-11-30]] Claude Code: progress sesi 24 sampai 27 Nov masuk vault; skill Hermes `video-produk-remotion`; naskah AISemut ep4 + ep2/ep3 tema terang; semua video Remotion digabung jadi `~/Projects/Video/video-remotion` (7,4 GB jadi 1,7 GB)
- [[2026-11-30|30 Nov (Hermes)]] panel admin jamy: Broadcast, Marketing, Gamifikasi & Sertifikat selesai, Challenges berjalan; course "Hermes dari Nol, Seri 3" tayang lokal + draf produksi `1796046982530333`; proyek `~/Projects/trading-bot` ditunda; `monitor-layout` dipasang

- [[2026-12-11]] analisis awal API Chekicha: root booking HTTP 404, endpoint transaksi belum terverifikasi; permintaan diagnosis crash quickshell dan run standup pagi tidak diproses
- [[2026-12-14]] [[Bot Trading]]: dokumentasi CariCuan di Mac, status Testnet, rotasi Lead AI, patch candle/Hybrid menunggu aktivasi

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
