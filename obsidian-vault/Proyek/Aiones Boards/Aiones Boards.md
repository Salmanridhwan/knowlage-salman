---
project: aiones
tipe: panduan
status: aktif
tanggal: 2026-10-28
folder: C:\Salman\PROJEK\aiones-boards
diperiksa: 2026-11-02
---

# Aiones Boards

Dashboard BUMD yang dibangun dari dokumen resmi lewat layanan RAG. Dulu bernama ApexPulse, folder diganti 2026-10-12.

## Lokasi dan jalur

- Kode lokal: `C:\Salman\PROJEK\aiones-boards`
- Repo: `Salmanridhwan/ApexPulse`
- Live: `app-boards.aiones.app`, site `s_1790915455396_8x6iu`, port 5027
- State lokal: `data/db.json`
- Cermin MySQL: `bumd_aionesboard` di `192.168.100.185:3310`, user `sql_bumd`

Setiap mutasi ditulis ke dua tempat. Membersihkan artefak uji berarti membersihkan keduanya, dan server harus dimatikan dulu sebelum mengedit `db.json`.

## Cara menjalankan

`npx tsx server.ts` di port 3000. Cek `GET /health`, nilai `persistence` harus `mysql`.

**Sebelum menguji UI: `npm run build` dulu.** `npm run dev` hanya menjalankan `tsx server.ts` (tidak ada Vite dev), dan `server.ts:6629` menyajikan `dist/` bila ada — jadi tanpa build, yang diuji adalah bundel lama. Terbukti 2026-11-02: `dist/` dibangun 18:22, sedangkan commit perbaikan `c0504e1` (23:12) belum masuk bundel, sehingga uji UI melaporkan bug yang sebenarnya sudah diperbaiki di sumber.

## Status verifikasi 2026-11-02 (peran: tester, tanpa mengubah kode)

- Unit test di HEAD `c0504e1`: **281 lulus / 0 gagal**.
- Regresi API/SSE (T3, T4) tetap seperti laporan pagi: P0-A sebagian lulus, P0-C lulus, P1-4 masih buta, P2-D belum lulus.
- Setelah `npm run build` (bundel `index-VWLUfAPZ.js`) uji UI pada HEAD:
  - **Lulus**: ekspor memuat **13 indikator + 5 berkas sumber** (di bundel lama hanya halaman aktif), mode presentasi 5 slide dengan grafik tergambar dan tanpa galat konsol, modal Bagikan, panel Gaya Semua.
  - **Belum lulus**: kop dashboard menulis "2 widget" untuk dashboard 13 widget (`App.tsx:1512` memakai `activeDashboard.widgets.length` = proyeksi halaman aktif); gerbang menu `⋯` (`App.tsx:1287`) dan status `disabled` "Gaya Semua" memakai array yang sama, jadi aksi bisa hilang walau halaman lain berisi widget.
  - **Temuan baru**: kartu KPI menampilkan delta ganda dengan dua format (`+8,2%` dan `+8,21%`; `+12,4%` dan "naik 12,4 persen"; NRW `-3,9%` vs "turun 1,77 poin persentase") — `KpiCard.tsx:216-241` mencetak `delta` dan `deltaLabel` berdampingan. Tabel ekspor mengisi "Nilai Capaian" chart dengan titik data terakhir tanpa format/unit (`Komposisi beban → 52.4`, `per wilayah → 161380`) — `ExportModal.tsx:137`.
  - Klarifikasi: label `periode: '2024'` itu **benar** (sumber `Laporan-Tahunan-PAM-JAYA-2024.pdf`); yang rusak hanya formatnya — string tersimpan sudah terpotong (`'Januari…'`, `'Januari–Okt…'`) dan chart kosong (`''`), serta `globalFilters.periode = '2026-Q1'` tidak cocok dengan kartu mana pun.
- Koreksi arsitektur: `dashboard.widgets` tingkat atas bukan bug hilangnya halaman, melainkan **proyeksi halaman aktif** sesuai aturan `src/services/dashboard/halaman.ts:5-14`; payload list/detail API membawa `halaman[]` lengkap (`[2,5,2,1,3]`).
- Terblokir lingkungan: uji cetak "Cetak / Simpan PDF" (tab browser bersama berpindah ke situs lain, dan masuk presentasi fullscreen menjatuhkan tab headless ke `about:blank`).
- Bersih: `git status` kosong, artefak uji (termasuk token sesi `data/.sesi-tmp.txt` dan `scripts/mint-sesi.ts`) sudah dihapus. Sisa **14 dashboard uji** PAM JAYA masih tersimpan untuk dihapus pemilik dari UI.
- Lanjutan hari yang sama: developer mengirim perbaikan `c0504e1` → `e583358` "Perbaiki temuan QA F-01..F-09" — diverifikasi 8 lulus + F-08 lulus dengan catatan desain (`npm test` 290/0, harness `satuanUntukButir` 17/17, run baru `dash-1793600299875`); laporan di [[Verifikasi-Perbaikan-2026-11-02-e583358]]; produksi di-redeploy ke `e583358` pada hari itu juga.

## Status verifikasi 2026-11-03 (peran: tester, tanpa mengubah kode)

- Dua ronde pada dua HEAD. Ronde pertama `89f19c3`: `npm test` **303 lulus / 0 gagal**, `tsc --noEmit` bersih, bundel `index-Cv20Iunz.js` → `index-BnW6Gq7_.js`. R-3 "Gaya Semua" **LULUS** lewat dua jalur (klik UI 12/12 widget di 5 halaman, sebelumnya 3/12; harness `terapkanGayaSemua` 14/14). R-2 **LULUS** di jalur asisten (`server.ts:3120` `chartTemplate: true`, replay 5/5 `chartId`) tapi **0/4 dan 0/7** di jalur Template Dashboard. R-1 plafon halaman dibuka (`MIN_WIDGET_HALAMAN` 4 → 6) tetapi run nyata tidak sampai selesai → laporan `Verifikasi-Perbaikan-2026-11-03-89f19c3.md` (berkas ini sempat mendarat di folder cache Hermes, dipindah ke vault pada 3 November).
- Ronde kedua `8b186f7` (8 commit sejak `89f19c3`, 26 file, +1.074/−129): `npm test` **313/0**, `tsc` bersih, bundel baru `index-CIOI2b-Z.js` → redeploy wajib, produksi masih `e583358`. Run nyata SSE di server lokal: `dash-1793698827682` (3 halaman, 20 widget, 5/5 `chartId`, 8 m 20 dtk) dan `dash-1793699759367` (5 halaman, 29 widget, 13/13 `chartId`, 8 `chartId` katalog unik, 4 m 57 dtk); `dash-1793698490748` dari `tpl-ringkasan` = 12 widget, 5 chart, **0 `chartId`**. Detail di `Verifikasi-Perbaikan-2026-11-03-8b186f7.md`.
- **P1 baru, belum diperbaiki**: `grid.h=2` dan `grid.h=4` sama-sama dirender setinggi 70 px sedangkan kanvas ECharts 100 px di kartu `overflow-y: hidden` → label sumbu X tidak pernah tampil dan angka KPI/donut/legenda terpotong. Kontrol pembanding: halaman `#/v/templates/chart` dengan renderer yang sama menampilkan label dengan benar, jadi akarnya ruang tinggi kanvas (`tataTinggiKanvas`/`BARIS_MIN` di `DashboardCanvas.tsx`), bukan `ChartEcharts`.
- Carry-over yang masih terbuka: N-01 (`KATA_UMUM` + gerbang `widgetKembar` di `susunHalaman.ts:257`), N-03 (elipsis di `subtitle` dan `dashboard.description`; `tanpaElipsis` hanya untuk `title`/`periode`), `pakaiChartKatalog` tidak menghapus `rancangan`, `gayaSemua.ts:33` menulis `gaya.chart[id]='default'`, `pilihChart` rapuh pada `xAxis` string, template gaya perlu pemanasan data (`409` progres 0/10). `tpl-gaya-kaca` tidak ada sebagai template — yang benar `kaca` (`GAYA_KACA` di `chartDesign.ts`), jadi 400/409 pada ronde pertama adalah salah id dari tester.
- Kendala throughput masih sama: `/extract` gagal karena `429` (ronde pertama 112-167 request, dua run tidak selesai >26 menit; ronde kedua 17 request 10 gagal dan 21/14 gagal, dua run tetap selesai).
- Ukuran kelulusan R-2 adalah `chartId` di `data/db.json`, bukan tampilan: `ChartEcharts` menggandakan data untuk `canvas`, sehingga `svg text` = 0 itu normal, bukan bug.
- Tombol "Selesai" di modal Gaya Widget hanya menutup modal (`GlobalStyleModal.tsx:176`); persistensi lewat "Simpan" di header kanvas. Diukur: Kaca → Selesai = 0/29 tersimpan; Blok → Selesai → Simpan = 29/29 (`desain=blok`, PATCH 200).
- Artefak QA sesi ini sudah dibersihkan (`scripts/mint-sesi.ts`, `data/.uji-*`, `data/uji-*.py`); log bukti `.uji-server*.log` dipertahankan. Metode ronde ini masuk skill `aiones-boards-dev` di `references/uji-dashboard-chat.md` §15.


## Dua jalur kerja

- Jalur A: `POST /extract` dengan skema dashboard (kpi, grafik, tabel, narasi) menghasilkan widget bertata letak.
- Jalur B: retrieval biasa untuk agregasi metadata, dipakai chatbot untuk pertanyaan bebas lewat `/query`.

## Pratinjau template dengan data asli

Galeri template memakai satu kanvas untuk dua keadaan, hanya angkanya yang berbeda. Tampilan contoh memakai angka dummy di dalam komponen replika, sedangkan pratinjau data asli memakai komponen yang sama dengan prop `nilai`.

- Tiga template, tiga replika: `tpl-ringkasan` (`DashboardReferensi`, aksen oranye), `tpl-analitik` (`DashboardAnalitik`, navy), `tpl-trafik` (`DashboardTrafik`, gelap cyan).
- Jembatan angka ada di `src/services/templates/nilaiTemplate.ts` lewat `nilaiDariWidgets`, `nilaiAnalitikDariWidgets`, dan `nilaiTrafikDariWidgets`. Fungsi ini hanya memetakan angka dokumen ke slot tetap, tidak menghitung ulang desain.
- Kedua keadaan dibungkus satu wadah di `DashboardTemplatesPage.tsx` dengan kelas `tema-<kunci>` dan `rounded-card p-1.5 -m-1.5`, jadi lebar, bingkai, padding, dan skala huruf identik.
- Slot tanpa angka dokumen dibiarkan kosong dengan teks "Belum ada angka di dokumen". Angka contoh tidak dipakai lagi saat pratinjau data asli.
- Judul kartu mengikuti nama seri dokumen bila isinya tidak cocok dengan judul template, misalnya kartu "Pesanan per Jam" yang berisi air terjual menjadi "Air terjual", dan "Rincian Beban" yang berisi pendapatan menjadi "Komposisi Pendapatan".
- Kunci cache gudang pratinjau memuat `tandaTemplate`, yaitu hash dari id, tipe, judul, dan ukuran grid tiap widget. Perubahan susunan otomatis membasiikan cache lama.
- Tombol simpan diletakkan tepat di kiri "Mode Presentasi". Tombol "Lihat Laporan Rinci" tetap di ujung kanan strip insight, teksnya dibatasi dua baris supaya tidak turun baris.

Jebakan baru: efek penggambar ECharts di komponen replika wajib memasukkan `nilai` ke array dependensi. Kalau hanya `[skala]`, judul dan teks ikut berganti tetapi kanvas grafik tetap memakai angka dummy karena data dokumen datang belakangan.

Dashboard hasil "Simpan sebagai dashboard" ikut memakai replika. Server menyimpan `replika: { templateId, nilai }` pada dashboard (`server.ts`, endpoint `POST /api/dashboards/dari-template`), lalu `App.tsx` merender `DashboardReferensi`, `DashboardAnalitik`, atau `DashboardTrafik` sesuai `templateId`. Ada tombol "Ubah tata letak" untuk membuka kanvas widget biasa bila susunannya perlu diedit, dan kembali ke tampilan template lewat tombol yang sama.

Jebakan: nilai replika disimpan sebagai JSON, sehingga komponen ikon (fungsi React) berubah menjadi objek kosong `{}`. Setiap pemakaian ikon dari nilai dokumen wajib melewati pemeriksaan `typeof === 'function'` atau `'$$typeof' in objek`, kalau tidak React gagal render dengan pesan "Element type is invalid".

## Tema

Midnight Indigo. Token di `src/index.css` memakai `@theme`: kanvas `#f7f8fa`, ink `#0f1729`, brand indigo `#4f46e5`, shell gelap `#0b1220`. Jangan menulis warna mentah seperti `sky-*` atau `slate-*` di JSX. Kartu flat, tanpa shadow.

## Jebakan yang sudah terbukti

- Tipe chart baru wajib didaftarkan di dua gerbang, rincian di [[Katalog Widget dan Tipe Chart]].
- Tab panel lama bisa menimpa config. Hard refresh sebelum menekan Simpan.
- Kalau API berperilaku seperti kode lama padahal UI sudah baru, ada proses server basi yang memegang port 3000.
- Tautan bagikan menyimpan mode saat dibuat (Read-Only atau Edit) di dalam token. Tautan lama selamanya Read-Only.

## Knowledge base nyata

Ada di `kb_chat`, berisi laporan tahunan Bank BJB 2025 sebanyak 19 dokumen. KB bawaan panel hanya berisi satu dokumen uji.

## Uji

- `npx tsx scripts/qa-demo-ui.ts` (QA 11 langkah)
- `npx tsx scripts/qa-alert-email.ts` (ambang alert dan email nyata)
- `scripts/tmp-uji-chat-ui.ts` memakai env `PROMPT_CHAT`, karena `PROMPT` bentrok dengan variabel bawaan Windows

## Struktur repo (terverifikasi 2026-10-28)

- `server.ts` satu berkas server, berisi 128 deklarasi endpoint `app.get/post/put/patch/delete`
- 9 halaman di `src/pages`: Admin, AlertsPage, AuditLogPage, ChartGalleryPage, DashboardList, DashboardTemplatesPage, Login, ManajemenBerkasPage, PermintaanDataPage, ShareView
- **Dihapus 2026-11-06:** grup menu Kinerja & Kepatuhan (Pelaporan Periodik, Tindak Lanjut Audit, Kesehatan Keuangan, Manajemen Risiko, Manajemen Aset, Perjanjian Kinerja, LKjIP) beserta 7 halamannya, ~40 endpoint `/api/pelaporan`, `/api/audit/temuan`, `/api/risiko`, `/api/aset`, `/api/perjanjian-kinerja`, `/api/lkjip`, `/api/keuangan`, dan 6 folder service (`laporan`, `audit`, `risiko`, `aset`, `kinerja`, `keuangan`). Data lama di database dibiarkan utuh.
- 25 komponen di `src/components`, termasuk DashboardCanvas, CatalogModal, ChatPanel, ShareModal, WidgetEditorModal, ImportDataModal, PresentationMode
- Skrip kerja: `npm run dev` dan `npm run start` sama-sama `tsx server.ts`, `npm run build` memakai vite, `npm run test` memakai node test runner, `npm run test:e2e` lewat `scripts/e2e.mjs`
- Cadangan basis data: `npm run backup` (`scripts/backup-db.mjs`), `npm run restore` (`scripts/restore-db.mjs`), `npm run backup:unggah` (`scripts/unggah-cadangan.ts`)

## Skill terkait

`aiones-boards-dev`, `apexpulse-dev`.

## Catatan turunan

- [[Katalog Widget dan Tipe Chart]] dua gerbang tipe chart dan pengambilan angka dokumen
- [[Tautan Bagikan]] mode Read-Only dan Edit, audit log
- [[Alert dan Email]] ambang dan pengiriman SMTP
- [[Deploy Boards]] site panel, basis data, cermin ganda

## Langkah berikutnya

- Catatan turunan yang belum dibuat: riwayat kurasi KB, skema audit log

## Catatan lengkap dari AGENTS.md (dipindah 2026-10-28)

Bagian ini berasal dari AGENTS.md sebelum dipindahkan, disimpan apa adanya supaya tidak ada detail yang hilang. Rapikan menjadi bagian bertopik saat catatan ini dirawat berikutnya.

`ApexPulse/`: dashboard BUMD yang di-generate dari dokumen resmi via RAG (layanan `https://rag.aiones.app/api/v1`). **Run**: `npx tsx server.ts` (port 3000; state `data/db.json` + **cermin MySQL `bumd_aionesboard`** — BUKAN `apexpulse`; `GET /health` melaporkan `persistence:"mysql"`. Tiap mutasi ditulis ke DUA tempat, jadi membersihkan token/artefak uji harus di keduanya, dan hentikan server dulu baru edit supaya tulisan lama tidak menimpanya). **Dua jalur**: Jalur A = `POST /extract` dengan skema dashboard (kpi/grafik/tabel/narasi) → widget rapi bertata letak; Jalur B = retrieval biasa (agregasi metadata). **Chatbot Q&A (2026-10-02)**: ChatPanel mendukung dual-mode — perintah dashboard ("buat dashboard ...", "hapus widget ...", "ubah diagram ...") memicu sintesis dashboard, sementara pertanyaan bebas ("berapa ...", "apa ...", "siapa ...", "?") langsung dijawab oleh LLM via `/query` RAG (Jalur B, `mode: 'prose'`) lengkap dengan kutipan halaman dokumen sumber resmi dan perender markdown tabel/bold/code. **KB nyata ada di `kb_chat`** (laporan tahunan Bank BJB 2025, 19 dokumen) — KB bawaan panel (`kb-vibecontent-...`) isinya cuma 1 dokumen uji. Katalog preset widget (45 preset) tidak lagi memakai angka contoh: `POST /api/widgets/ambil-data` mengambil angka nyata dari dokumen (skema per-fokus kpi/grafik/tabel/narasi, plus percobaan kedua dengan pertanyaan bersih dari jargon bila istilah internal BUMD tidak ada di dokumen) — kalau dokumen tidak memuat, UI menampilkan pesan gagal dan tidak menambah widget. Uji: `npx tsx scripts/qa-demo-ui.ts` (QA 11 langkah), `scripts/tmp-uji-chat-ui.ts` (generate lewat UI, prompt dari env **`PROMPT_CHAT`** karena `PROMPT` bentrok dengan variabel bawaan Windows `$P$G`). Catatan: tab panel yang lama bisa menimpa config, hard refresh sebelum Simpan. Detail kredensial hanya di `data/db.json` dan MySQL, jangan pernah dicetak. **Alert/email (2026-10-02)**: kanal email nyata via nodemailer/SMTP (`src/services/mailer.ts`; env `SMTP_HOST/SMTP_PORT/SMTP_USER/SMTP_PASS/MAIL_FROM/ALERT_EMAIL_TO` — kosong = in-app saja & `sentEmail` tidak pernah diklaim true) + evaluasi ambang jujur (`src/services/alerts.ts`, bandingkan nilai indikator dokumen; aturan seed NRW≥25/NPL≥5/BOR≥85 **tidak** menyala karena nilai dokumen 22,4/2,42/78,5 — untuk demo pakai mis. NRW≥20). Uji: `npx tsx scripts/qa-alert-email.ts` (juga e2e HTTP dengan `API_BASE` bila server hidup). **Tautan bagikan (2026-10-07)**: mode akses ditentukan SAAT MEMBUAT tautan (Read-Only atau Bisa Edit), **tanpa PIN**; mode terkunci di dalam token sehingga tautan lama (bentuk string `dash-xxx` di `kv.shareTokens`) selamanya Read-Only. Tautan mode edit memakai kanvas yang SAMA dengan pembuat (`DashboardCanvas`): pindah urutan (drag), ubah lebar (strip tepi), edit, koreksi manual, gandakan, hapus → semua disimpan via `PATCH /api/share/:token` (403 untuk read-only, tiap entri tercatat di audit log sebagai 'Editor Tautan Publik' dengan ringkasan +N/-N). Halaman read-only/embed tetap tampilan bersih tanpa kanvas. **Bilah panduan mode-edit DIHAPUS (2026-10-08, permintaan user)** — kalimat "Tautan ini bisa diedit tanpa PIN, ..." tidak lagi tampil di halaman tautan; bilah pemberitahuan Read-Only tetap ada. Gotcha: kalau API berperilaku seperti kode lama padahal UI sudah baru, ada proses server basi memegang port 3000 (matikan SEMUA listener lalu jalankan ulang). **Galeri Template Chart (2026-10-07)**: entri sidebar grup "Referensi" → **HALAMAN** `src/pages/ChartGalleryPage.tsx` (`viewMode='charts'`, lazy load; awalnya modal, diganti halaman atas permintaan user) menampilkan SEMUA 31 tipe visualisasi dengan pratinjau bentuk asli + rekomendasi pemakaian (menjawab apa / pakai untuk / batasnya / contoh indikator BUMD) dari `src/services/spec/rekomendasiTipe.ts`; batas tipe analitik mengikuti `SYARAT_TITIK_ANALITIK`. **Penting: tipe chart baru wajib didaftarkan di DUA daftar gerbang — `TIPE_CHART` (`WidgetRenderer.tsx`) dan `TIPE_ECHARTS` (`ChartEcharts.tsx`)** — kalau tidak, kartu menampilkan "Tipe widget X tidak dikenali" atau kosong tanpa galat (pernah terjadi pada 7 tipe analitik). Pratinjau memakai angka contoh dan diberi label; menambah widget tetap lewat katalog (angka dokumen).

## Katalog chart tunggal (2026-10-30)

Satu katalog desain, dua lapis. Chart default 31 tipe untuk dashboard biasa, lalu template chart per template dashboard: Pijar (13 wajah), Lensa (11), Nadi (14 ditambah wajah strip sistem operasi). Semua halaman template kini memanggil satu perender `src/components/widgets/WidgetChart.tsx` yang juga satu-satunya pemanggil `buildOpsi`. Audit akhir menunjukkan nol opsi ECharts tulisan tangan, nol kanvas `div ref`, nol tabel buatan halaman di enam berkas `Dashboard*.tsx`.

Wajah yang dipindahkan dari halaman ke katalog. Strip sistem operasi menjadi chart baru `strip-os` di `varianNadi.tsx`. Strip KPI wilayah memakai `kpi-strip` yang kini bisa berisi banyak petak, satu kategori tetap satu petak mendatar dan satuan tiap petak dititipkan di `DataChart.catatan`. Tabel wilayah memakai `tabel-ringkas` dengan bidang baru `DataChart.tabel`, yaitu kepala, baris, kolom sorot, dan ambang warna.

Perbaikan tampilan yang menyusul. `deretSpark` membuat sparkline KPI memakai deret kecil bila seri utama hanya satu titik. Progres target menampilkan lima baris dengan warna palet per program, bukan satu warna. Legenda pai dan donat di kanan, legenda area dan garis disembunyikan bila hanya satu seri atau lebih dari delapan titik.

## Pratinjau template dan dokumen sumber

Pengisian pratinjau menanyakan satu angka per kartu ke layanan dokumen, karena itu garis KPI rata dan progres target hanya satu baris walau dokumennya memuat deret. Fungsi `mintaDeret` di `src/services/templates/isiDariRag.ts` menambahkan permintaan deret dua belas bulan untuk kartu KPI dan gauge, serta permintaan seluruh baris program untuk kartu progres target dan tabel.

Dua jalur penyegaran. Unggahan baru di repositori dokumen kini menggeser `kbTersinkronPada` dan menjalankan pengisian ulang di latar belakang, sebelumnya pratinjau tetap memakai angka lama sampai Sinkron RAG dijalankan admin. Pengguna juga bisa menekan tombol Perbarui di halaman Template Dashboard yang memanggil `POST /api/templates/segarkan`, jadi tidak perlu mengunggah ulang. Entri pratinjau disimpan per instansi, template, dan versi KB, sehingga perubahan apa pun hanya terpakai setelah versi bergeser.

Dokumen sumber contoh ada di `docs/sumber-dokumen/`. Nama berkas memakai pola `pam-jaya-<kategori>-<isi>-<periode>.md`. Template Pijar ternyata template keuangan, judul kartunya Total Saldo Kas, Pendapatan Usaha, Beban Operasional, Laba Bersih, Ikhtisar Pendapatan, Rincian Beban, Komposisi Beban, Arus Kas, Transaksi Terbaru, Tren Pendapatan, dan Progres Target. Dokumen teknis berisi NRW dan air terjual tidak mengisi kartu itu, jadi dokumen sumber wajib memakai istilah keuangan tersebut.

## Gotcha deploy ke panel

Dua hal yang membuat pipeline gagal padahal build lokal lolos. Pertama, `credential.helper` di mesin ini `helper-selector` sehingga `git push` diam menunggu jendela kredensial, obatnya `gh auth setup-git`. Kedua, `src/services/chart/status.ts` mengimpor `data/status-desain.json` sementara `data/` masuk `.gitignore`, jadi berkas itu harus ditambahkan paksa dengan `git add -f`.

Rilis aktif: `rel_1793602984728_1yu3q` di situs `s_1790915455396_8x6iu` (app-boards.aiones.app), commit `e583358` — redeploy 2026-11-02 seusai putaran QA; rilis sebelumnya `rel_1793333243680_igh0z` (`9871341`, 30 Okt) tertinggal 3 hari dan tetap sebagai target rollback.

Per 3 November 2026 pukul 21:15 produksi **masih** `e583358` (`/api/versi` → `{"versi":"Cv20Iunz"}`, `/health` ok di dua node PM2) padahal `origin/main` sudah `8b186f7`. Redeploy tertahan di sisi perkakas: `kroombox_*` tidak termuat karena variabel `MCP_KROOMBOXPANEL_API_KEY` belum pernah di-set, panel membalas 401 (isi ulangnya lewat `C:\Salman\PROJEK\aiones-boards\scripts\Set-kroombox-token.ps1`, lalu restart Hermes — lihat [[Panel Kroombox]]). Bundel yang siap naik hasil build lokal: `index-CIOI2b-Z.js`, 404.280 B, sha256 `2c8e7fdb89e8959438b8ac815b389a443c9cef0264fc51934fe77a9aff1f8a5a`.

## Keadaan setelah pull 2026-11-01 (commit `f93033a`, pekerjaan rekan)

`git pull --ff-only` 733892d..f93033a di `C:\Salman\PROJEK\aiones-boards` membawa: template dashboard ke-4 "Kaca" (3 halaman, `referensi/DashboardKaca.tsx`) dan `ReplikaHalaman.tsx` sebagai satu renderer untuk galeri, presentasi, dan dashboard tersimpan; katalog 30 chart (tambah batang kapsul, cincin capaian, air terjun neraca, sankey, radar, gauge, peta panas, treemap) dalam 11 gaya (Default, Pijar, Lensa, Nadi, Kaca, Tirta, Aurora, Neon, Blok, Bento, Koran) dengan mode terang/gelap per gaya; menu akun di sidebar (`AkunMenu.tsx`) dan ganti sandi mengikuti tema; halaman masuk/daftar dirombak dengan alur "Lupa kata sandi" (`POST /api/auth/lupa-sandi`, jawaban seragam, dibatasi); modul builder baru `src/services/builder/susunHalaman.ts` (281 baris) dan `halamanDiminta.ts`. `server.ts` bertambah ±344 baris; `package.json` tidak berubah.

## Bug terbuka builder halaman banyak (ditemukan lewat uji 2026-11-01, kode belum disentuh)

Uji end-to-end pembuatan dashboard via chat (dokumen PAM JAYA, prompt halaman bernomor): 5 halaman terbentuk sesuai segmentasi, 23 widget, 29 sitasi, `modeUsed "Jalur A (LLM JSON)"`, latensi 571 dtk. Empat cacat bersumber di kode builder, bukan prompt:

1. `tokenBermakna` (`src/services/builder/halamanDiminta.ts` baris 40) membuang isi kurung — "NRW (kehilangan air)" menjadi token `nrw` saja dan tidak dikenali sebagai kartu yang sudah ada → KPI ganda (43,85% vs 41,2%) dalam satu halaman. Obat: pertahankan isi kurung.
2. `butirTerwakili` (berkas sama, baris 140) tidak mengenal sinonim — "Warga terlayani" (936.480) dobel dengan "Jumlah Pelanggan" (951.640).
3. `generate.ts` baris 271 memakai judul balikan RAG apa adanya → akhiran "— dasar: …" dan elipsis ikut menjadi judul kartu. Obat: pakai `t.butir` yang dirapikan untuk widget `hd-*`.
4. Butir yang tidak ada di dokumen diganti data tetangga tetapi judul butir dipertahankan — kartu "Tren Kualitas Layanan" isinya air terjual bulanan.

Batas layanan RAG yang terbukti: pengisian butir per halaman dibatasi 4 pekerja bersamaan (lebih → HTTP 429); sapuan penuh 10 area tanpa cache 400–620 dtk (karena itu `estimasiDetik` UI dipatok 600), dengan cache ±45 dtk.

## Verifikasi regression 2026-11-02 (HEAD `c0504e1`, `npm test` 281/281, peran tester — kode tidak disentuh)

Perbaikan rekan `5bb0fe2` + `3432515` + `c0504e1` diuji ulang dengan T3 (5 halaman, 18 indikator) dan T4 (3 halaman, adversarial).

LULUS: angka tetangga hilang (satuan semua kartu cocok) · metrik kembar hilang · hitungan widget balasan kini dari halaman final dan cocok dengan kanvas (T3 "13 widget di 5 halaman", T4 "3 widget di 2 halaman") · **nilai 13/13 kartu identik lintas hari dan lintas rebuild cache** · judul dashboard tanpa "& Lainnya" · halaman tanpa data tidak dibuat dan disebut jujur. Bug lama 1, 2, dan 4 tertutup; bug 3 tinggal elipsis (butir 5 di bawah).

MASIH CACAT, dengan akar yang sudah diisolasi:

1. **Akar "beban operasional" ditolak** — `satuanUntukButir` (`src/services/builder/halamanDiminta.ts:323`) mencocokkan `rasio` tanpa batas kata, sehingga kata **"operasional"** (o-p-e-**r-a-s-i-o**-n-a-l) membuat butir apa pun diklasifikasikan `["persen"]`, mendahului cabang `uang`. Kartu "Rp miliar" lalu dibuang `validasiDataButir` dan masuk keranjang *"Ada angka di dokumen tetapi bukan indikator yang diminta"* (`server.ts:3160`) — kalimat yang menyalahkan permintaan pengguna. Teruji dengan `validasiDataButir` langsung: `beban operasional`, `biaya operasional`, `pendapatan operasional`, `jumlah operasional harian` → `boleh=["persen"]`, validasi `Rp miliar` gagal; butir `beban` (tanpa "operasional") diterima 968,4 Rp miliar, padahal dokumennya menulis "Nilai Beban Operasional Januari sampai Oktober 2026 sebesar Rp 968,4 miliar". Obat: `\brasio\b` dan cek urutan sebelum `uang`.
2. `dashboard.widgets` tingkat atas masih salinan halaman pertama (`server.ts:3093`): T3 2 dari 13, T4 1 dari 3. Konsumen UI sudah pindah ke `semuaWidget`, payload mentah tetap menyesatkan.
3. `valid.alasan` per butir hanya masuk `logSummary` (`generate.ts:322`) yang tidak pernah dicetak maupun dikirim di SSE — hanya ada 3 event `step` + `result`. "Dokumen tidak memuat" vs "validasi salah" tidak bisa dibedakan dari luar.
4. Field `periode` dua jalur: `Januari…`, `Januari–Okt…`, `Oktober 2026`, dan berpindah antar-run, sementara `subtitle` sudah seragam lewat `periodeSeragam`.
5. Echo RAG belum bersih: kartu "Sampel memenuhi baku mutu (Kualitas Air)…" (elipsis di judul).
6. Tipe chart tidak stabil antar sapuan walau angka identik ("Komposisi beban" donut → bar).
7. Langkah progres "8 dari 18 indikator halaman ditemukan" vs kanvas 13 widget — penghitung hanya menghitung kartu `hd-*` dari daftar butir, kartu jalur lain tidak ikut.

Batas layanan terbaru: pekerja butur turun ke 2 + satu putaran ulang (tidak ada 429 pada run ini); sapuan penuh 10 area **9 mnt 57 dtk**; cache sapuan habis dalam ±9 jam (run 2 Nov harus sapuan ulang). Bucket `gagalLayanan` tetap tidak pernah terisi, jadi jalur `⚠️ ... layanan sedang sibuk` (`server.ts:3163`) belum terbukti berfungsi.

Sisa uji: 14 dashboard uji (12 dari 1 Nov + `dash-1793584024261`, `dash-1793584456186` dari 2 Nov) masih di `db.json` + cermin MySQL, dihapus sendiri dari UI oleh pemilik. Cakupan yang belum diuji: render UI dashboard hasil chat (halaman 2/3, mode presentasi, tombol Gaya, ekspor), alur edit setelah chat, instansi selain PAM JAYA.

## Alur 3 role (2026-11-06, commit `58f39b6`)

Aplikasi sekarang membedakan tiga peran dengan pagar di server, bukan hanya di menu: `pengguna` (User Instansi) mengajukan permintaan data dan tidak bisa menyentuh dashboard, `admin` (Admin Instansi) menganalisis dokumen dan menyusun halaman untuk instansinya sendiri, `superadmin` (Admin Aiones) mengelola platform lintas instansi.

Dokumen pendamping:

- **[[Alur 3 Role]]** — perjalanan satu permintaan data dari pengguna sampai menjadi halaman, tabel siapa-boleh-apa, pagar yang tidak bisa dilewati, dan batas yang masih ada.
- **[[Laporan Verifikasi 2026-11-06]]** — apa yang lulus di browser, tiga cacat yang ditemukan dan diperbaiki, dan daftar jujur apa yang belum terverifikasi.

Ringkas perubahan sejak `e583358`:

- Permintaan Data sebagai pintu kerja: pengguna mengajukan, admin menindaklanjuti di Kotak Masuk.
- Analisis dokumen menghasilkan butir berkategori + sitasi; hanya butir yang disetujui boleh menyusun halaman.
- Halaman bisa disusun dari butir (`POST /api/dashboards/dari-butir`) dan disempurnakan lewat asisten tanpa tombol mode — asisten membedakan pertanyaan dari permintaan ubah halaman, hasilnya selalu usulan + Terapkan.
- Panel Admin Aiones: ringkasan lintas instansi, kuota AI per instansi, jejak audit berfilter, dan penjagaan agar Admin Aiones terakhir tidak bisa diturunkan.
- Antrean analisis: batas 2 berjalan bersamaan, klaim ber-lease di database (dua instance PM2 tidak menganalisis dokumen yang sama), kuota harian per instansi, analisis gagal tidak memakai kuota.

Belum terverifikasi dan tetap menjadi risiko rilis: jawaban model AI (RAG & usulan membalas 502 di lingkungan pengembangan), unggah dokumen lewat KMS, dan layar Katalog Data yang belum dibuat.
