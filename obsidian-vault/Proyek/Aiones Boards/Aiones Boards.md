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

Diserahkan ke Claude Code: [[Serah Terima ke Claude Code]] (keadaan kerja, perintah, penjaga, dan pekerjaan yang belum selesai).

## Dokumen ringkasan teknis dan operasional (2026-11-24, Claude Code)

- PDF 3 halaman `~/Downloads/Ringkasan Teknis dan Operasional Aiones Boards.pdf`, format mengikuti dokumen AutoCashier: Tinjauan Sistem, Arsitektur PL dan AI, Integrasi RAG, Infrastruktur dan Operasional, Alur Penggunaan, Skalabilitas.
- Belum ada nama tim/kontributor. Chunking dan model embedding di sisi KMS belum terverifikasi.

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


## Analisis dokumen otomatis (2026-11-08)

Dokumen yang masuk dibaca sendiri oleh server, hasilnya di-cache, dan cache ikut disegarkan saat ada data baru.

- Antrean `src/services/analisis/otomatis.ts`: kunci `tenantId|berkasId` (satu dokumen diantrekan sekali), maksimal 2 berjalan bersamaan (RAG membalas 429 kalau dipanggil beruntun), antrean dibatasi 200, kuota habis → `tertunda-kuota`
- Pemicu: `POST /api/berkas/unggah`, impor data ke kanvas, dan `tautkanLampiranKePermintaan()` saat berkas dilampirkan; foto dilewati
- Manual dan otomatis memakai satu fungsi `analisisSatuBerkas()` di `server.ts`, jadi cache, kuota, dan audit tidak bisa berbeda; jejak audit otomatis bernama "Analisis Dokumen Otomatis" dengan pelaku "Sistem (otomatis)"
- Cache: `putusanCache` (sidik dokumen + sidik basis + pagar 30 hari), `perluSegarTerbaru()` satu baris per berkas, `AUTO_SEGARKAN_MAKS` bawaan 2 (`0` mematikan penyegaran otomatis)
- `IsiDokumenPanel.tsx` menyegarkan diri tiap 5 detik (maksimal 24 kali) selama masih ada lampiran tanpa hasil; pengawasan `GET /api/analisis/otomatis` (admin)
- Selama `RAG_PROVIDER=mock`, `POST /api/analisis` tetap menolak dengan "Provider RAG sedang mode 'Mock' (data contoh), bukan dokumen instansi." — RAG asli butuh `RAG_PROVIDER=http` + `RAG_API_URL` + `RAG_API_KEY`
- Antrean hidup di memori proses: restart menghapus pekerjaan yang menunggu, tetapi hasil yang sudah selesai tetap di DB

## Perbaikan asisten chat (2026-11-11)

Dari uji `/api/chat` 50 percobaan (31 berakhir `rag_error`) dan laporan "halaman kedua dari chat, chart kosong". Plan: `.hermes/plans/2026-11-11_2330-aiones-chat-dan-halaman-lanjutan.md`.

- Kartu usulan chat kosong: model menulis kartu `bar` tanpa `chart` dan validasi meloloskannya. Sekarang model cukup memberi `butirId` + `bentuk`, server membangun kartu lewat `bangunDariButir()` → `butirKeWidget()` (`usulan.ts`). Kartu grafik tanpa deret dan tabel tanpa baris ditolak `angkaMasukAkal`.
- "buatkan halaman kedua/lanjutan/baru": `niatHalamanBaru()` (`niatUbahHalaman.ts`). Usulan membawa `halamanBaru: { judul }`, Terapkan menyisipkan halaman baru tepat setelah halaman asal dan membukanya. Dulu kartu ditumpuk ke halaman aktif (5 → 9 kartu).
- `ragClient.query` mode prose kini mengulang 429/502/503/504 sampai 3 kali dengan `retry_after_seconds`, selama tenggat masih cukup. Kueri cadangan yang gagal tidak lagi membuang hasil kueri pertama.
- Pertanyaan tentang dashboard sendiri (jumlah/nama halaman, sumber data kartu X) dijawab dari metadata lewat `src/services/chat/metaDashboard.ts`, `actionTaken: 'meta_dashboard'`.
- `adalahPertanyaanDokumen` menolak kalimat agregasi nilai ("rata-rata nilai piutang per dokumen").
- Kartu kosong yang sudah terlanjur masuk halaman Ringkasan dari uji sebelumnya tidak diperbaiki otomatis, hapus manual dari kanvas.
- Tes: `tests/usulanChatHalamanBaru.test.ts`. `npm test` 576/0.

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
- `scripts/tmp-uji-chat-ui.ts` memakai env `PROMPT_CHAT`, karena `PROMPT` bentrok dengan variabel bawaan Windows

## Struktur repo (terverifikasi 2026-10-28)

- `server.ts` satu berkas server, berisi 128 deklarasi endpoint `app.get/post/put/patch/delete`
- 9 halaman di `src/pages`: Admin, AlertsPage, ChartGalleryPage, DashboardList, DashboardTemplatesPage, Login, ManajemenBerkasPage, PermintaanDataPage, ShareView
- **Dihapus 2026-11-06:** grup menu Kinerja & Kepatuhan (Pelaporan Periodik, Tindak Lanjut Audit, Kesehatan Keuangan, Manajemen Risiko, Manajemen Aset, Perjanjian Kinerja, LKjIP) beserta 7 halamannya, ~40 endpoint `/api/pelaporan`, `/api/audit/temuan`, `/api/risiko`, `/api/aset`, `/api/perjanjian-kinerja`, `/api/lkjip`, `/api/keuangan`, dan 6 folder service (`laporan`, `audit`, `risiko`, `aset`, `kinerja`, `keuangan`). Data lama di database dibiarkan utuh.
- 25 komponen di `src/components`, termasuk DashboardCanvas, CatalogModal, ChatPanel, ShareModal, WidgetEditorModal, ImportDataModal, PresentationMode
- Skrip kerja: `npm run dev` dan `npm run start` sama-sama `tsx server.ts`, `npm run build` memakai vite, `npm run test` memakai node test runner, `npm run test:e2e` lewat `scripts/e2e.mjs`
- Cadangan basis data: `npm run backup` (`scripts/backup-db.mjs`), `npm run restore` (`scripts/restore-db.mjs`), `npm run backup:unggah` (`scripts/unggah-cadangan.ts`)

## Skill terkait

`aiones-boards-dev`, `apexpulse-dev`.

## Catatan turunan

- [[Katalog Widget dan Tipe Chart]] dua gerbang tipe chart dan pengambilan angka dokumen
- [[Tautan Bagikan]] mode Read-Only dan Edit, audit log
- [[Alert dan Email]] pengiriman SMTP (fitur ambang sudah dihapus 2026-11-11)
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
- Panel Admin Aiones: ringkasan lintas instansi, kuota AI per instansi, dan penjagaan agar Admin Aiones terakhir tidak bisa diturunkan.
- Antrean analisis: batas 2 berjalan bersamaan, klaim ber-lease di database (dua instance PM2 tidak menganalisis dokumen yang sama), kuota harian per instansi, analisis gagal tidak memakai kuota.

Belum terverifikasi dan tetap menjadi risiko rilis: jawaban model AI (RAG & usulan membalas 502 di lingkungan pengembangan), unggah dokumen lewat KMS, dan layar Katalog Data yang belum dibuat.

## Dua jalur pembuatan dashboard (2026-11-09)

Pembuatan dashboard sekarang bercabang dua, dipilih lewat satu layar sebelum apa pun dibuat:

1. **Dari data permintaan pengguna** — muncul daftar butir yang sudah terbaca dari dokumen instansi dan sudah disetujui admin, langsung dikelompokkan per kategori. Pengguna mencentang data mana yang mau tampil, memberi judul, lalu server menyusun kartunya. Ini menutup keluhan "dari Workspace terlihat belum ada data" yang sebelumnya hanya bisa dilihat dari dalam satu permintaan.
2. **Dari template** — galeri Template Dashboard yang sudah ada (6 template deck).

Kanvas kosong tetap tersedia lewat tautan kecil "Mulai kanvas kosong" di layar yang sama.

Berkas yang berubah:

- `server.ts` — endpoint baru `GET /api/butir-data` (wajib sesi; filter `status`/`kategori`; non-admin hanya melihat butir dari permintaannya sendiri, balasan memuat `total`, `perKategori`, `butir`).
- `src/pages/PilihDataPage.tsx` — **halaman penuh** pemilih data dengan rute `#/v/data`: kepala halaman, pencarian, chip filter kategori, kartu data per kategori (checkbox, angka ringkas, dokumen sumber, pilih-semua), dan bilah aksi tetap di bawah (judul + "N tersedia · M dipilih" + Buat). Dibuka dari menu sidebar "Pilih Data" maupun dari layar pilih cara.
- `src/components/PilihCaraBuat.tsx` — layar dua kartu jalur, menyebut jumlah data siap pakai; pilihan "Dari data permintaan" berpindah ke halaman `#/v/data`.
- `src/components/Sidebar.tsx` — menu **Pilih Data** di grup Workspace (tepat di bawah "Semua Dashboard"), aktif saat `currentView === 'data'`.
- `src/pages/DashboardList.tsx` — tombol "Dashboard Baru" membuka layar pilih cara; tombol "Gunakan Asisten AI" di keadaan kosong diganti "Pilih data" yang membuka halaman itu.
- `src/App.tsx` — rute `data` masuk `HALAMAN_SAH`, judul breadcrumb, dan tombol Asisten mengapung hanya tampil di kanvas (`viewMode === 'workspace'` dan ada dashboard aktif).

Bukti uji 2026-11-09: `tsc --noEmit` bersih, `npm test` 552 lulus / 0 gagal. Di browser (instansi PAM JAYA, 3 butir Keuangan): menu sidebar **Pilih Data** membuka halaman `#/v/data` (tahan muat ulang langsung), tiga butir tampil di kelompok KEUANGAN dengan chip filter "Semua/Keuangan"; dua butir dicentang lalu dashboard dibuat dan terbuka di kanvas dengan 2 kartu; tombol Asisten tidak muncul di daftar dashboard, halaman Pilih Data, maupun galeri template, muncul di kanvas. Pintu lain (Dashboard Baru → Dari data permintaan) juga mendarat di halaman yang sama. Dashboard uji dihapus lagi setelah pemeriksaan.

Catatan: instansi yang belum punya butir disetujui (mis. Yayasan Pendidikan Telkom) melihat keadaan kosong dengan penjelasan, bukan daftar palsu.

## Pilih Data: pantauan otomatis dan sebab daftar kosong (2026-11-09)

Halaman Pilih Data sekarang menyegarkan dirinya sendiri setiap 12 detik (dan saat tab kembali aktif) lewat `GET /api/butir-data`. Setelah tombol "Analisis ulang" ditekan, jeda dipersempit ke 4 detik selama satu menit. Indikator di kepala halaman: "Menyegarkan sendiri saat ada dokumen baru · terakhir HH.MM".

Endpoint `/api/butir-data` kini juga mengirim `ringkas`: `dokumen` (jumlah dokumen yang punya catatan analisis), `selesai`, `berjalan` (status `antri`/`proses`), `gagal` (5 terakhir: id analisis, berkasId, judul, galat), `menunggu` (butir belum disetujui), dan `diperbaruiPada`. Atas dasar itu halaman menyebut keadaan kosong dengan tepat, bukan pesan umum:

- analisis gagal → nama dokumen + pesan galat + tombol **Analisis ulang** (`POST /api/analisis/:id/ulang`);
- analisis berjalan → keterangan bahwa data akan muncul sendiri;
- butir ada tetapi belum disetujui → jumlahnya + tombol Kotak Inbox;
- analisis selesai tetapi 0 butir → "Dokumen sudah dianalisis, angkanya tidak terbaca", lengkap dengan dugaan sebab (dokumen hanya gambar/tabel pindai, atau indikator tidak dikenali).

Catatan penting: peringatan kegagalan hanya ditampilkan bila belum ada data sama sekali, supaya tidak menutupi daftar yang sudah bisa dipakai.

### Kasus nyata 2026-11-09 (instansi Yayasan Pendidikan Telkom)

Dokumen `Sipil SPM 2026 (1).xlsx` sudah ada (sidebar: "1 dokumen") tetapi halaman kosong. Penelusuran: analisis pertama **gagal** — `Layanan RAG menolak permintaan (HTTP 502)`. Setelah "Analisis ulang" ditekan, status berubah `selesai` dengan `jumlahButir: 0`, `kategoriTerdeteksi: []`. Jadi bukan bug halaman: dokumen itu memang tidak menghasilkan satu butir pun. Halaman sekarang menyatakan hal itu beserta langkah berikutnya.

Bukti uji: `tsc --noEmit` bersih, `npm test` 552 lulus. Di browser, pantauan terbukti berjalan (3 permintaan `/api/butir-data` tambahan dalam 28 detik, cap waktu "terakhir" ikut berubah tanpa muat ulang). Instansi PAM JAYA tetap menampilkan 3 data Keuangan tanpa kotak kegagalan; YPT menampilkan pesan "angkanya tidak terbaca".

Penting saat menguji: `npm run dev` menjalankan `vite build && tsx server.ts`, jadi perubahan `.tsx` TIDAK terlihat sampai `npx vite build` dijalankan ulang. Tab headless juga melaporkan `visibilityState: 'hidden'`, sehingga pantauan diam; aktifkan `Emulation.setFocusEmulationEnabled` sebelum menyimpulkan pantauan mati.

## Unggah dokumen tanpa isian metadata (2026-11-09)

Formulir "Unggah Berkas Baru" di Repositori Dokumen tidak lagi menanyakan Judul, Kategori, Unit/Departemen, Tahun, Jenis, dan Catatan. Yang tersisa hanya kotak seret berkas, tombol "Pilih Berkas", lalu "Unggah berkas".

Nilai yang dulu diisi manusia sekarang diturunkan:

- **judul** = nama berkas tanpa ekstensi, garis bawah/strip diubah jadi spasi (`Sipil_SPM-2026.xlsx` → `Sipil SPM 2026`);
- **kategori** = `Dokumen Instansi` (tetap);
- **tipe repositori** = `photo` bila MIME `image/*`, selain itu `document`;
- tahun, departemen, catatan tidak dikirim (opsional di server).

Perubahan server di `/api/berkas/unggah`: `judul` jatuh ke nama berkas dan `kategori` jatuh ke `Dokumen Instansi` sebelum `validasiMetadata`, jadi klien lama yang tidak mengirim metadata tetap diterima. `scripts/e2e-peran.mjs` disesuaikan (tidak lagi mengisi `input-judul`/`input-kategori`, pemeriksaan daftar memakai `berkas uji` dari nama berkas).

Bukti uji: `tsc --noEmit` bersih, `npm test` 552 lulus. Panel unggah diperiksa di browser — nol isian teks, tidak ada `input-judul`. Unggahan tanpa metadata diuji lewat endpoint (`nama`, `ukuran`, `tipe`, `isiBase64` saja) → 201, judul `uji-tanpa-isian.txt`, kategori `Dokumen Instansi`; berkas uji itu langsung dihapus lagi.

## Pilih Data: kepala halaman dikosongkan (2026-11-09)

Atas permintaan user, seluruh teks pengantar di halaman Pilih Data dihapus: tombol kembali "Semua Dashboard", judul "Pilih Data untuk Dashboard", paragraf penjelas, baris "Menyegarkan sendiri saat ada dokumen baru · terakhir HH.MM", dan tombol "Muat ulang". Halaman kini langsung dibuka dengan kotak pencarian, chip kategori, lalu daftar butir.

Ikut dihapus: judul besar di navbar untuk mode `data` (`App.tsx`, syaratnya `viewMode !== 'workspace' && viewMode !== 'data'`) — breadcrumb kecil "Pilih Data" tetap ada sebagai penunjuk posisi. State `diperbaruiPada`, helper `jam()`, dan ikon `ArrowLeft`/`RefreshCw` yang tak terpakai dibersihkan dari `PilihDataPage.tsx`.

Pantauan otomatis 12 detik tetap berjalan (tidak terlihat, tanpa teks indikator). Tanda "sedang menyegarkan" hanya muncul sebagai spinner di bilah aksi bila perlu.

Bukti: `tsc --noEmit` bersih, `npm test` 552 lulus, dan di browser teks "Pilih Data untuk Dashboard"/"Menyegarkan sendiri"/"Muat ulang" sudah tidak ada; isi halaman langsung chip `Semua | Keuangan` dan data.

Catatan operasional: `npm run dev` = `vite build && tsx server.ts`, jadi setelah mengubah `.tsx` wajib `npx vite build`. Kalau perubahan belum tampak, kosongkan cache peramban (`Network.clearBrowserCache`) lalu buka `/?v=2` — nama bundel berubah (mis. `index-KgXGSeii.js`).

## Analisis dokumen: baca sel langsung, setujui otomatis, cache tahan dokumen baru (2026-11-09)

Sebab angka tidak muncul pada lima dokumen YPT, dan yang diubah:

- `petakanKeluaranRag` hanya mengenal bentuk lama `kpi/grafik/tabel`, sedangkan Jalur A mengembalikan `widgets` — ekstraksi yang berhasil pun dibuang dan analisis selalu 0 butir.
- Pencarian vektor RAG tidak menemukan isi sel `.xlsx` (berkas `.txt` di basis yang sama berhasil dijawab). Karena itu `ekstrakLembarBerkas` di `server.ts` membaca spreadsheet langsung dari berkasnya: 21 lembar Sipil SPM → 16 butir, dengan sitasi nama lembar.
- `statusButirAwal` (keyakinan tinggi + sitasi → `disetujui`) sudah ada tetapi tidak pernah dipanggil; sekarang dipakai di `jalankan.ts`. Butir hasil baca sel diberi `keyakinan: 'tinggi'`, jadi otomatis disetujui.
- `POST /api/analisis/butir/setujui-semua` untuk butir lama yang sudah terlanjur `draf` (67 butir YPT disetujui).
- Analisis satu berkas kini selesai 1–3 detik (sebelumnya 3+ menit lewat RAG, hasilnya 0 butir).
- Cache: baris analisis bermetode `tabel-lokal` tidak dibatalkan oleh sidik basis dokumen, jadi mengunggah dokumen baru hanya menganalisis dokumen baru itu. Bukti: `POST /api/analisis` tanpa `segarkan` → `dariCache: true`, 0,9 detik.
- Kotak "dokumen gagal dianalisis" hanya menampilkan kegagalan terakhir per berkas; baris gagal yang sudah tergantikan dihapus saat analisis berikutnya selesai dan lewat `DELETE /api/analisis/:id`.
- `ringkas.selesai` di `/api/butir-data` dihitung per dokumen (dulu menghitung baris analisis, tampak 9 dari 5 dokumen).
- Pemanggilan RAG dibatasi 2 sekaligus (`denganIzinRag`) dan `/extract` mengulang 429/502/503/504 dengan jeda 4 dtk lalu 8 dtk.

Hasil akhir YPT: 5 dokumen, 67 butir disetujui (Sipil 11, Piutang 15, Tim Pengadaan 15, Anggaran 12, Marketing 14), `gagal: []`, `menunggu: 0`.

## Cakupan analisis: butir per kolom angka (2026-11-09)

Sebelumnya hanya ringkasan (2 kolom angka terkuat per lembar) yang disimpan: 67 butir untuk 5 dokumen, padahal isi berkasnya ribuan sel angka. Sekarang `butirDariKolomLembar` di `server.ts` membuat satu butir untuk SETIAP kolom angka (minimal 3 angka), dengan label baris sebagai kategori, nama lembar + kolom di judul, dan sitasi "Lembar X, kolom Y, N baris". Batas: 400 kolom/dokumen, 36 titik/kolom, 600 butir/dokumen (`normalisasiButir` batas dinaikkan hanya untuk `metode: tabel-lokal`).

Hasil setelah dianalisis ulang: **700 butir** (Sipil 101, Piutang 37, Tim Pengadaan 190, Anggaran 190, Marketing 182). `/api/butir-data?status=disetujui` = 759 KB.

Denominator kolom angka >=3 nilai per berkas: Sipil 127, Piutang 24, Pengadaan 231, Anggaran 205, Marketing 168. Selisih yang masih tersisa berasal dari nama kolom kembar dalam satu lembar dan aturan normalisasi butir; kalau perlu dilengkapi, longgarkan dedupe nama di `butirDariKolomLembar`.

## Unggah dokumen baru langsung terbaca otomatis (2026-11-09)

Alur: `POST /api/berkas/unggah` → `segarkanSetelahDokumen` → `antrePenyegaranAnalisis` → `antreAnalisisOtomatis` (maks 2 paralel, kunci `tenantId|berkasId`) → `jalankanAnalisis` dengan ekstraktor baca-sel.

Perbaikan tambahan: `perluSegarTerbaru` tidak lagi mengantrekan ulang berkas bermetode `tabel-lokal`. Sebelumnya setiap unggahan memicu analisis ulang SEMUA dokumen (butir sempat terhapus lalu dibangun ulang, terukur 700 → 510 → 700).

Uji ujung-ke-ujung dengan berkas xlsx uji: unggah 201 → analisis otomatis selesai dalam 5 detik, 7 butir berstatus disetujui, total butir 700 → 707 tanpa penurunan, `berjalan: 0`, dokumen lain tidak tersentuh. Berkas dan analisis uji sudah dihapus, kembali 700 butir / 5 dokumen.

## Butir lintas timeline digabung + filter periode (2026-11-09)

Dua pola timeline dikenali di `butirDariKolomLembar` (`server.ts`):

1. **Satu lembar per periode** (`anggaran Biaya Jan 2026`, `Feb 2026`, …): kolom dengan nama sama digabung jadi satu butir, `seri` = satu deret per periode, `periodeTersedia` diisi daftar periode.
2. **Kolom berisi bulan** dalam satu lembar (`JANUARI`, `FEBRUARI`, … 12 kolom): seluruh kolom bulan dijadikan satu butir per lembar dengan 12 deret. Deteksi judul bulan mencari di sekitar baris judul (±3 baris), karena baris judul laporan sering bertingkat.

Penanda lain:
- Baris judul kini dipilih dari baris TERPADAT dalam 20 baris pertama, bukan baris pertama berisi dua teks — dulu nama perusahaan di baris 1 dianggap judul sehingga kolom bulan tak pernah dikenali.
- Lembar tanpa penanda waktu tidak digabung, supaya kolom bernama sama di lembar berbeda tidak tercampur.
- Judul kolom berupa angka atau terlalu pendek ("0", "-") diganti "<lembar> · per periode".
- Angka tidak dijumlah/dirata-ratakan; hanya deret yang sudah ada yang dikumpulkan.

Hasil: 700 butir → **499 butir**, dengan **22 butir multi-periode** (Target/Tahun 9 periode, Rinci Perbulan 12 periode, laba rugi jan-Sept 11 periode, dan lain-lain). Sipil dan Tim Pengadaan tidak punya dimensi bulan (lembarnya per unit: UMUM, FIF, FTE…), jadi tidak ada yang digabung.

UI `PilihDataPage.tsx`: baris chip **Periode** (Semua periode + tiap periode, urut kronologis) muncul bila ada >1 periode; kartu butir gabungan menampilkan "N periode · Jan 2026, Feb 2026, …".

## Penggabungan butir lintas dokumen (dinamis) (2026-11-09)

`gabungButirLintasDokumen()` di `server.ts` dijalankan setiap kali `/api/butir-data` dan `/api/dashboards/dari-butir` dibaca, jadi bereaksi sendiri terhadap dokumen baru tanpa analisis ulang dokumen lama dan tanpa menyimpan duplikat.

Aturan: butir dengan nama indikator sama (dinormalkan: huruf kecil, tanda baca dibuang) tetapi periode berbeda digabung menjadi satu butir; `seri` = satu deret per periode, `periodeTersedia` = daftar periode terurut kronologis, `anggotaIds` = jejak butir asal, `sitasi.dokumen` = daftar dokumen. Butir tanpa periode dan kelompok yang periodenya sama persis tidak digabung.

Pendukung:
- Lembar bertanggal ("Anggaran Okt 2026") kini menamai butirnya dengan nama kolom saja, bukan "<lembar> · <kolom>", supaya dokumen susulan satu bulan bisa bergabung dengan indikator yang sama di berkas lain.
- `ekstrakLembarBerkas` tidak lagi menolak berkas yang judulnya tanpa ekstensi; hanya jenis yang jelas bukan lembar angka (pdf/docx/gambar/txt) yang dilewati. Berkas yang baru diunggah dan belum muncul di daftar repositori tetap dicoba diunduh lewat id-nya.
- Hasil ringkasan widget tidak lagi menjadi syarat: berkas kecil boleh hanya menghasilkan butir per kolom.

Bukti uji: unggah `ANGGARAN SUSULAN 2026` (Okt+Nov) → butir "Target / Tahun" bergabung 9 → 11 periode; unggah `ANGGARAN DESEMBER 2026` → 12 periode; unggah `ANGGARAN JANUARI 2027` → **13 periode dari 4 dokumen dalam 5 detik setelah unggah**, tanpa klik, dan jumlah kartu di Pilih Data tidak bertambah (tetap 486 butir, 22 gabungan). Ketiga berkas uji sudah dihapus.

## Pilih Data memakai lebar penuh (2026-11-09)

`PilihDataPage.tsx` tidak lagi dibatasi `max-w-5xl mx-auto` pada kepala, isi, maupun kaki halaman. Semua bagian memakai `w-full`, sehingga tidak ada ruang kosong kiri-kanan di layar lebar.

Daftar butir memakai kolom adaptif: `grid-cols-1 md:grid-cols-2 xl:grid-cols-3 2xl:grid-cols-4` (dulu hanya dua kolom mulai `lg`). Padding tepi dirapatkan ke `px-4 sm:px-5`, jarak atas kepala `pt-4`.

## Pilih bentuk chart saat menyusun dari data (2026-11-09)

Di bilah bawah halaman Pilih Data ada baris **"Tampilkan sebagai"** yang muncul setelah data dicentang. Pilihannya disaring supaya hanya bentuk yang cocok dengan data terpilih:

- Angka — hanya bila semua butir terpilih punya nilai tunggal tanpa deret
- Batang — maksimal 8 titik dan rata-rata label <= 11 karakter
- Batang mendatar — dipakai justru ketika batang tegak tidak cocok (label panjang atau titik banyak)
- Garis / Area — minimal 3 titik
- Donat — satu deret, 2–6 potongan, semua nilai tidak negatif
- Tabel — selalu tersedia

Ambangnya sengaja disamakan dengan `pilihChart` (`src/services/builder/susunHalaman.ts`) supaya bentuk yang ditawarkan tidak berubah setelah halaman dibuat. Bila pilihan lama tidak lagi cocok (mis. ada nilai negatif), pilihan otomatis pindah ke bentuk pertama yang tersedia.

Alur: `POST /api/dashboards/dari-butir` menerima `bentuk`; daftar putihnya `kpi, bar, hbar, line, area, pie, donut, table`. `butirKeWidget`/`butirKeHalaman` menerima `opsi.bentuk` dan memakainya sebagai tipe dasar sebelum dinormalkan `pilihChart`. Gaya tetap default (dashboard tanpa `tema`, kartu memakai gaya bawaan).

Bukti uji API: donat → `donut/donat-tebal`, batang → `bar/bar-tegak-sorot`, area → `area/area-gradasi`, garis → `line/garis-tren`, semuanya bertema default. Dashboard uji sudah dihapus.

## Pratinjau chart dari kartu data di Pilih Data (2026-11-09)

Klik teks pada kartu data membuka pratinjau chart (gaya default). Kotak centang tetap terpisah: klik teks memakai `preventDefault` sehingga tidak ikut mencentang.

Isi pratinjau: nama butir, dokumen/halaman, periode (atau jumlah periode), pemilih bentuk yang cocok untuk butir itu saja, dan kartu chart setinggi 360 px memakai `WidgetCard` dengan `preview`.

Bentuk yang dipakai: pilihan "Tampilkan sebagai" bila cocok untuk butir tersebut, kalau tidak bentuk pertama yang cocok, dan bila butirnya tidak punya angka, muncul keterangan bahwa angka tidak bisa digambar.

Penataan ulang pendukung: logika bentuk dipindah ke fungsi modul `hitungBentuk(terpilih)` supaya daftar bentuk untuk satu butir dan untuk banyak butir memakai aturan yang sama. `kunciPeriode`, `periodeTersedia`, dan `kategoriTersedia` tetap memo di dalam komponen.

## Perbaikan pratinjau kosong (2026-11-09)

Gejala yang dilaporkan: sebagian kartu diklik menghasilkan panel kosong, sebagian lain bentuknya tidak muncul.

Sebab yang ditemukan:
- 52 dari 486 butir punya deret yang seluruh nilainya nol; donat/lingkaran dari nilai nol tidak menghasilkan potongan apa pun (diuji dengan echarts SSR: SVG-nya hanya 2 path tanpa irisan), jadi panelnya tampak kosong. Donat kini hanya ditawarkan bila ada minimal satu nilai bukan nol.
- Bentuk "Tabel" dulu tidak punya `table` sama sekali untuk butir yang hanya berderet, sehingga tabel kosong. `butirKeWidget` sekarang menyusun tabel dari deretnya sendiri.
- Angka deret dibersihkan sebelum digambar: titik yang tidak berisi angka dibuang dari semua deret sekaligus supaya sumbu-X dan deret tetap sejajar, nilai non-finite tidak pernah masuk echarts.

Jaring pengaman:
- `PenjagaRender` (error boundary) membungkus pratinjau, jadi kartu yang gagal digambar menampilkan pesan, bukan membuat halaman kosong.
- `PratinjauKartu` memeriksa kanvas 1,5 detik setelah tampil; bila tidak ada satu pun piksel yang berbeda dari latar, kartu diganti tabel angka aslinya (`data-testid="pratinjau-angka"`). Deret yang seluruhnya nol langsung memakai tabel tanpa menunggu.

Catatan: diagnosis lewat browser tidak bisa diselesaikan karena sesi browser uji gagal dimasukkan (harness browser error pada impor). Pemeriksaan yang dipakai: render 486 butir x 8 bentuk lewat `react-dom/server` (3888 render, 0 galat) dan uji echarts SSR untuk donat bernilai nol.

## Satu kartu, banyak periode, pemilih di dalam kartu (2026-11-09)

Koreksi arah: penggabungan periode BUKAN hanya chip filter di halaman Pilih Data. Satu indikator beda periode harus menjadi SATU widget di dashboard, dan widget itu sendiri punya pemilih periode.

Bentuk data: `WidgetSpec.periodeData: Array<{ periode, xAxis, series }>` diisi `butirKeWidget` bila `periodeTersedia.length > 1` dan jumlahnya sama dengan jumlah deret. `chart` tetap memuat seluruh deret (dipakai untuk "Semua periode"), dan `periodeAktif` mencatat periode yang sedang tampil.

`WidgetCard` menyimpan indeks periode di state lokal (bukan di dashboard), memilih periode terbaru saat kartu baru tampil, dan menggambar lewat `widgetTampil` — salinan widget dengan `chart.xAxis`/`chart.series` dari periode terpilih. Opsi "Semua periode" hanya muncul bila semua periode punya kategori yang sama persis (kalau berbeda, menggabungkannya akan salah sumbu).

Bukti: dashboard uji dari `btr-anl-1794238708762-fheua-13` menghasilkan satu widget `line` dengan `periodeData` 12 entri (Jan–Des), 36 titik per periode, xAxis sama, chart bawaan 12 seri. Dashboard uji sudah dihapus.

## Filter periode di halaman Pilih Data dihapus (2026-11-09)

Setelah setiap kartu punya pemilih periode sendiri, baris chip "Periode" di kepala halaman Pilih Data tidak diperlukan lagi. Yang dihapus: state `periodeAktif`, `URUTAN_BULAN`, `kunciPeriode`, memo `periodeTersedia`, penyaringan butir berdasarkan periode, dan blok JSX `data-testid="filter-periode"`.

Yang tetap ada: keterangan di kartu data ("12 periode · Jan, Feb, Mar …") sebagai informasi bahwa butirnya memuat banyak periode.

## Kerapian pratinjau: label panjang, banyak kategori, banyak periode (2026-11-10)

Masalah: batang mendatar dengan 36 kategori berlabel panjang di dalam kotak 360 px membuat label sumbu-Y bertumpuk dan angka di ujung batang berdesakan; opsi "Semua periode" pada 11 periode x 36 kategori menghasilkan ratusan batang.

Perbaikan:
- Tinggi pratinjau mengikuti jumlah kategori: `max(360, min(1600, kategori*26+96))` untuk batang/bar, wadah modal menggulir (`max-h-[70vh]`), lebar modal `max-w-5xl`.
- Label sumbu-Y batang mendatar dipotong: `width: 150, overflow: 'truncate'`, nama utuh tetap di tooltip (berlaku di semua dashboard, bukan hanya pratinjau).
- "Semua periode" hanya ditawarkan bila kategori <= 12; di atas itu dropdown hanya berisi periode satu per satu (bawaan: periode terbaru).
- Nama data di kartu Pilih Data dibatasi dua baris (`line-clamp-2`) dengan nama penuh di tooltip, supaya tinggi kartu seragam.

## Bentuk chart dari katalog Template Chart (2026-11-10)

Daftar bentuk pendek (6 tipe) diganti katalog: `src/services/chart/bentukCocok.ts` menyaring `CHART_DEFAULT` (38 chart) berdasarkan profil butir, lalu halaman Pilih Data menampilkan hasilnya sebagai chip yang digulir mendatar.

Yang ditawarkan (21 kandidat, terpakai sampai 15 per butir):
- satu angka: `kpi-kartu`, `kpi-strip`
- batang tegak: `bar-tegak`, `bar-tegak-sorot` (≤8 titik, label rata-rata ≤11 karakter), `bar-kapsul` (≤2 seri)
- batang mendatar: `bar-mendatar-peringkat`, `daftar-progres` (nilai 0–100)
- dua seri: `bar-tumpuk`, `combo-batang-garis`, `area-banding`
- tren: `garis-tren`, `area-gradasi` (≥3 titik)
- komposisi: `donat-tebal`, `donat-tipis` (1 seri, 2–8 potongan, semua ≥0, total >0), `treemap-porsi`, `alur-tahap`, `corong-pipeline`
- lain: `radar-aspek`, `air-terjun` (butuh nilai negatif), `titik-bersumbu`, `tabel-ringkas`

Tidak ditawarkan karena datanya tidak ada di butir: semua chart butuh target (gauge, cincin progres, kpi-target, bar-*-target, progres-target), peta wilayah (butuh provinsi), jadwal gantt (butuh tanggal), kotak sebaran (butuh kuartil), peta panas (butuh dua dimensi), sankey (butuh pasangan alur), papan isu / tabel status (butuh kolom status).

Alur: `POST /api/dashboards/dari-butir` menerima `chartId`; hanya id yang ada di `CHART_DEFAULT` yang dipakai, dan `butirKeWidget` memakai tipe katalog serta MELEWATI `pilihChart` supaya pilihan pengguna tidak diganti.

Uji: 486 butir x bentuk yang ditawarkan dirender lewat `buildChartOption` + echarts SSR; seluruh bentuk menghasilkan gambar (0% kosong kecuali donat 2-butir yang irisannya memang sangat kecil).

Perbaikan donat kosong: periode awal kartu kini periode terakhir yang PUNYA ANGKA, bukan periode terakhir — bulan berjalan yang masih nol dulu membuat donat tidak menggambar apa pun.

## Pratinjau tidak lagi kosong: fase muat, cache, penanda data kurang (2026-11-10)

Penyebab kartu "ngeblank" saat diklik: area grafik dibiarkan kosong selama chunk echarts (~850 KB, `grafik-*.js`) belum selesai diunduh. Di jaringan lambat klik pertama terlihat rusak, dan kalau unduhannya gagal janji `echartsPromise` yang ditolak tersimpan selamanya sehingga grafik tidak akan pernah muncul.

Perbaikan:
- `ChartEcharts` menyimpan fase `muat | siap | gagal`; selama memuat tampil "Menyiapkan grafik…", bila gagal tampil "Grafik belum bisa dimuat" + tombol **Coba lagi** (menaikkan penghitung `ulang` yang jadi dependensi efek render).
- `loadEcharts()` mengosongkan `echartsPromise` bila impor gagal, jadi percobaan berikutnya benar-benar mengunduh ulang.
- Halaman Pilih Data memanggil `preloadEcharts()` saat mount, bukan menunggu klik pratinjau pertama.
- Daftar butir disimpan di `localStorage` (`pilih-data-cache-v1`) dan ditampilkan lebih dulu; jawaban server selalu menimpa cache, jadi dokumen baru tetap masuk sendiri. Selama masih salinan tersimpan muncul penanda "data tersimpan, memperbarui…" (`data-testid="status-cache"`). Bila server gagal, pesan galat diberi keterangan "Menampilkan data tersimpan."
- Pratinjau memberi tahu jumlah angka yang belum terisi (`titikBelumTerisi`, `data-testid="peringatan-titik-kosong"`), bukan menampilkan grafik rapi yang sebenarnya bolong. KPI tanpa angka tunggal kini jatuh ke tabel isi sel, bukan kartu kosong.

## Layar kosong setelah bundel baru: penjaga galat + percobaan ulang potongan (2026-11-10)

Gejala: halaman `#/v/data` kosong total (tanpa sidebar, tanpa pesan) sesudah aplikasi diperbarui. Penyebab yang paling masuk akal: tab masih menjalankan bundel lama sementara berkas potongan (`PilihDataPage-<hash>.js`) sudah dihapus oleh build baru. Impor dinamis gagal, React membongkar seluruh pohon, dan karena tidak ada penjaga galat di akar aplikasi, yang tersisa hanya layar kosong.

Perbaikan:
- `src/components/PenjagaGalat.tsx` dipasang di `main.tsx` membungkus `App`. Galat unduhan potongan (`dynamically imported module`, `Importing a module script failed`, `ChunkLoadError`) memicu `location.reload()` otomatis sekali per 30 detik (penanda `sessionStorage: pemulihan-bundel`); galat lain menampilkan pesan + tombol Muat ulang beserta teks galatnya.
- `lazyAman()` di `App.tsx` menggantikan 11 `React.lazy`: impor dicoba ulang sekali setelah 400 ms sebelum menyerah, sehingga tab lama biasanya pulih sendiri.

Bukti: probe Puppeteer (server kedua di port 3198 dengan salinan `data/db.json`, login akun seed `admin@gmail.com` sandi `123`, cookie Secure disalin manual) membuka 12 kartu Pilih Data dan 4 bentuk per kartu: kanvas/svg terender semua, 0 galat konsol. Halaman yang sama sebelum perbaikan tidak dapat direproduksi kosong di lingkungan bersih, jadi penyebab layar kosong user disimpulkan dari mekanisme bundel, bukan dari data.

## Satu indikator beda bulan jadi satu butir (2026-11-10)

Keluhan: kartu "Pendapatan Jan 2026", "Pendapatan Feb 2026", … tampil terpisah padahal satu indikator; seharusnya satu widget dengan filter tanggal.

Akar masalah di `gabungButirLintasDokumen` (server.ts): pengelompokan memakai nama UTUH, sehingga "… Jan 2026" dan "… Feb 2026" tidak pernah bertemu. Ditambah `butirDariKolomLembar` menamai butir dengan nilai total kolom (`· 15231281407.649996`) saat sel judul berisi angka.

Perbaikan:
- `buangPeriode()` membuang nama bulan, tahun 4 digit, ekor `· <angka>`, keterangan `(kol X)`/`kolom X`, dan frasa `per periode` → jadi nama inti.
- Kunci kelompok = `nama inti | huruf kolom`; kolom B Januari dan kolom B Februari bertemu, kolom H tetap sendiri.
- Kelompok yang periodenya bertumpuk (beberapa kolom angka dalam satu lembar) dipecah menurut urutan kolom, lalu tiap pecahan digabung lintas periode dengan nama `… · kolom N`.
- `namaKelompok()` memberi nama akhir: inti + huruf kolom bila ada, atau nomor kolom hasil pecahan.
- `bukanBesaran()` (saat ekstraksi) dan `deretNomorUrut()` (saat baca) membuang kolom nomor urut (1,2,3,…) dan kolom kode akun (410201, 410302, …): keduanya angka tetapi bukan besaran yang bisa digrafikkan.

Hasil pada data YPT: 486 → 470 butir. Kartu "Pendapatan Jan/Feb/… · <nilai>" yang tadinya 16 (dan 19 kartu Pendapatan seluruhnya) menjadi 7 kartu per kolom (`Pendapatan · kolom H/I/1/2/3/L/O`), masing-masing 2–9 periode, dan tiap kartu membawa `periodeData` sehingga punya dropdown periode (dibuktikan: `POST /api/dashboards/dari-butir` → 1 widget, periodeData 9 entri Jan–Sep).

## Kartu Pendapatan: lima kolom asli dengan nama jelas (2026-11-10)

Pertanyaan user: apa beda "kolom H, I, 1, 2, 3, L, O" dan apakah bisa disatukan. Jawabannya dari berkas aslinya (Anggaran 2026 FIX, lembar "Pendapatan <bulan> 2026", judul dua tingkat baris 4–5):

- H Target/Tahun = target setahun, I = target bulan berjalan, J = target s.d. bulan berjalan
- K Realisasi = realisasi bulan berjalan, L = realisasi s.d. bulan berjalan
- M Sisa Anggaran = sisa bulan berjalan, N = sisa s.d. bulan berjalan, O = sisa anggaran setahun

Target, realisasi, dan sisa TIDAK boleh disatukan (besaran berbeda). Yang memang kembar: kolom 2 = kolom L dan kolom 3 = kolom O, karena satu butir dinamai huruf kolom, yang lain dinomori urut.

Perbaikan:
- `barisJudul` di `butirDariKolomLembar` dipilih dari banyaknya SEL TEKS, bukan sel berisi. Baris angka selalu lebih padat, sehingga dulu baris data dianggap judul dan nama kolom jatuh ke nilai total.
- `rapiJudulKolom()` menggabungkan judul kelompok + sub-judul menjadi "Target setahun", "Realisasi s.d. bulan berjalan", "Sisa anggaran setahun", dst.
- Data lama diperbaiki sekali jalan: butir dicocokkan ke kolom lembar lewat isi serinya (toleransi geser 0–4 baris), lalu digabung. Penting: butir disimpan di MySQL `butir_data`, bukan `data/db.json`. Menyunting db.json tidak berpengaruh, dan server menimpanya lagi saat flush. Lakukan saat server dimatikan.
- Saat melebur, nama seri harus diisi nama periode; butir satu-bulan menyimpan nama seri sebagai nilai total ("524500000"), bukan bulan.

Hasil: 28 kartu mentah Pendapatan menjadi 5 kartu (Target setahun, Target bulan berjalan, Realisasi bulan berjalan, Realisasi s.d. bulan berjalan, Sisa anggaran setahun), masing-masing 9 periode Jan–Sep 2026, dan tiap kartu punya dropdown periode. Total butir 470 → 468.

## Perbaikan nama butir berlaku untuk semua dokumen (2026-11-10)

Setelah kasus Pendapatan, keluhan yang sama ternyata ada di seluruh dokumen: 23 butir bernama seperti "VISUALISASI · 7", 107 butir berakhiran "(kol X)", 11 butir "per periode". Semuanya gejala satu akar: baris judul lembar tidak terbaca, sehingga nama kolom diambil dari nilai sel.

Perbaikan di `butirDariKolomLembar` (server.ts):
- `barisJudul` dipilih dari banyaknya SEL TEKS (bukan sel berisi), karena baris angka selalu lebih padat dan dulu dianggap judul.
- `rapiJudulKolom()` menggabungkan judul kelompok dan sub-judul, dan MENGABAIKAN sub-judul yang berupa angka ("460649371", "46302") karena itu isi sel.
- Judul kolom yang ternyata angka diganti "Kolom <huruf>".
- `namaLembarInti()` (nama lembar tanpa bulan/tahun) dipakai sebagai awalan nama butir DAN sebagai kunci pengelompokan. Tanpa ini, lembar "anggaran Biaya Jan 2026" dan "Pendapatan Jan 2026" punya judul kolom sama sehingga angkanya bercampur dalam satu butir.
- `POST /api/analisis/:id/ulang` kini TIDAK menolak (409) untuk dokumen `tabel-lokal`: pembacaan sel tidak memakai kuota model, dan pembangunan ulang butir justru perlu setiap kali cara baca diperbaiki. Dokumen jalur RAG tetap dikunci.

Hasil pembangunan ulang 5 dokumen YPT (semua http=201):
- ekor angka: 23 → 0
- "kolom N": 0
- total butir 481 → 482, butir multi-periode 24
- nama "(kol X)" (116) dipertahankan: itu kolom kembar dengan judul sama (mis. banyak kolom "TGL"), jadi huruf kolom adalah pembeda yang jujur.

Cara membangun ulang: POST /api/analisis/<id>/ulang dengan body {"abaikanKuota":true} (cookie sesi admin). Skrip sementaranya sudah dihapus; langkahnya cukup lewat tombol Ulang analisis di panel admin.

## Nama "kolom aja" dan "huruf-huruf saja" (2026-11-10, lanjutan)

Keluhan susulan: masih ada kartu bernama cuma "Kolom", atau cuma huruf ("A · I"), dan "Kolom M · kolom M".

Sebab dan perbaikannya:
- `kolomDariNama()` membaca akhiran "Kolom M" sebagai identitas kolom, lalu `namaKelompok()` menempelkan "· kolom M" lagi → "Kolom M · kolom M". Kini nama yang sudah menyebut kolom tidak ditambahi lagi.
- `rapiJudulKolom()` menerima bagian judul berisi 1–2 huruf (sel berisi "A", "I") sebagai judul → nama "A · I". Kini bagian berisi ≤2 huruf dianggap kosong, dan judul kolom yang tidak terbaca memakai "Kolom <huruf>".
- Sub-judul (baris di bawah baris judul) hanya dipakai kalau baris itu SEMUA TEKS. Kalau ada angkanya, itu baris data — dulu menghasilkan nama seperti "Vendor · AMAQITA. CV".
- Kolom dengan judul pendek ("Saldo", "Total", "Bayar") diberi awalan nama lembar supaya tidak berdiri sendiri tanpa konteks.
- Jalur cadangan `judulKolom` (saat judul & sub-judul kosong) juga menolak nilai angka; dulu butir bisa bernama "VENDOR · 13".

Hasil pembangunan ulang kelima dokumen: nama janggal (ekor angka, "kolom" saja, huruf saja, akhiran "(n)") = 0 di semua dokumen. Total butir 552, 24 di antaranya multi-periode; kartu "anggaran Biaya · …" dan "Pendapatan · …" tetap 8+8 dengan 9 periode.

Catatan: 89 butir berakhiran "Kolom X" itu kolom yang sel judulnya memang kosong di berkas — huruf kolom dipakai supaya asalnya bisa dilacak.

## Konteks butir dan judul satu huruf (2026-11-10)

Pemeriksaan konteks: setiap butir menyimpan dokumen, lembar, huruf kolom, dan contoh nilai. Contoh lembar "UMUM" pada Sipil SPM: baris 1 adalah judul kolom — A No, B Pengadaan, C Keterangan, D Portofolio, E Vendor, F Status, G PIC, H Nilai + PPN11% Telyu, I Nilai Non-PPN11% Tel-U, J Jangka Waktu, K Deadline, L Beban, M Margin, N SPPH, O TGL, P No (kolom No kedua).

Kesalahan yang ketemu saat mengecek: aturan "judul ≤2 huruf dianggap kosong" terlalu galak sehingga "No" (judul sungguhan) ikut dibuang dan kolomnya jatuh ke "Kolom A" / "Kolom P". Sekarang hanya judul SATU huruf ("A", "I") yang dibuang.

Hasil: 478 butir, 24 multi-periode, tinggal 9 nama "Kolom X" (lembar Marketing yang sel judulnya memang kosong). Nama sekarang menyebut lembar dan kolom: "PWT · Nilai + PPN11% Telyu", "PWT · TGL (kol S)", "Rencana Pengadaan · Pendapatan", "VENDOR · Jumlah Pekerjaan (Bungkus)".

Catatan untuk pekerjaan berikutnya: kolom tanggal (Deadline, TGL) tersimpan sebagai angka serial Excel (46093, 46214), bukan tanggal. Perlu dikonversi supaya terbaca manusia dan bisa dipakai sumbu waktu.

Selesai 2026-11-10: kolom tanggal kini jadi jumlah per bulan. Rinciannya di [[Serah Terima ke Claude Code]], bagian "Poin 3-5 dikerjakan".

## Judul kolom berulang diberi nama dokumennya (2026-11-10)

Langkah 1 dari dua usulan, tanpa menghapus apa pun. Di lembar pengadaan, baris judul berisi banyak kolom berlabel sama: N SPPH, O TGL, P No, Q TGL, R SPH, S TGL, T No, U BAKN, V TGL, W SPK, X TGL, Y No, Z BAUT BAST, AA TGL, AB No, AC PAKTA, AD INV, AE TGL, AF INV, AG TGL, AH AMD, AI TGL, AJ NO, AK SL, AL TGL.

Aturan yang dipakai (`namaBerpasangan` di `butirDariKolomLembar`): kalau judul sebuah kolom generik (TGL, Tanggal, No, Nomor) dan muncul lebih dari sekali di baris judul, namanya digabung dengan judul bermakna terdekat di sebelah KIRI yang bukan generik. Hasilnya "TGL SPPH", "No SPPH", "TGL SPH", "No SPH", "TGL BAKN", "TGL SPK", "TGL BAST", "TGL PAKTA", "TGL INV", "TGL AMD", "TGL SL".

Perbaikan lain yang ikut perlu:
- `namaLembarInti` tidak lagi membuang bulan yang berdiri sendiri, karena "FEB" di berkas Sipil SPM adalah kode fakultas, bukan Februari.
- `buangPeriode` hanya membuang bulan yang berpasangan dengan tahun ("Jan 2026"), bukan bulan sendirian.
- Nama kembar dari dua dokumen berbeda dibedakan dengan nama dokumennya ("FEB · Jangka Waktu (Tim Pengadaan 2026)"), bukan dengan penanda posisi.

Hasil: 137 butir berakhiran keterangan kolom turun jadi 10; 0 nama dimulai "·"; total butir 546 (naik dari 478 karena kolom yang dulu bertabrakan namanya kini terpisah, bukan karena ada yang dibuang); 24 butir multi-periode; kartu anggaran Biaya dan Pendapatan tetap 8+8 dengan 9 periode. Kolom nomor urut dan kolom nol TIDAK dihapus sesuai permintaan.

## Fitur Rekomendasi AI: dashboard lengkap sekali klik (2026-11-10)

Rencana: `C:\Salman\AI Agent\.hermes\plans6-11-10_210500-rekomendasi-ai-dashboard.md`

Alurnya: halaman Pilih Data → tombol **Rekomendasi AI** → server menyusun beberapa halaman sekaligus → dashboard tersimpan → kanvas langsung terbuka.

Yang dibuat:
- `src/services/analisis/rekomendasi.ts` — mesin penyusun. `skorButir` menilai angka tunggal, panjang deret, variasi, dan jumlah periode; deret 1..N (nomor urut) dihukum, deret semua-nol dibuang dari kandidat. `pilihChart` memilih satu chart katalog lewat `bentukCocok` (tren waktu → garis, komposisi ≤8 → donat, banyak kategori → batang mendatar, satu angka → KPI kamp; sisanya tabel).
- `POST /api/dashboards/rekomendasi` — butir boleh dipilih (`butirIds`) atau dibiarkan kosong (semua butir disetujui, sudah digabung lintas dokumen). Menyimpan dashboard dengan `halaman[]` + `halamanAktifId`, audit log "Buat Dashboard Rekomendasi".
- `PilihDataPage` — tombol "Rekomendasi AI" di sebelah "Buat dashboard"; aktif selama ada data termuat, tidak menuntut centang.

Susunan halaman: **Ringkasan** (sampai 4 KPI + 2 grafik teratas) → satu halaman per kategori (maks 6 kartu) → **Rincian Angka** (3 tabel). Batas bawaan 6 halaman; `maksHalaman` bisa dikirim 1–10.

Dua pembatas yang dipelajari saat menguji:
- Satu halaman tidak boleh berisi enam garis tren; chart yang sudah dipakai dua kali diganti alternatif berikutnya yang tetap cocok dengan data. Tanpa ini kartu sulit dibedakan.
- Kolom tanggal/nomor/kode berisi angka tetapi bukan indikator: "Total Deadline" tidak boleh jadi KPI (regex `bukanKpi`).

Bukti uji (data nyata 546 butir, 2026-11-10): 5 halaman, 23 kartu, 0 dashboard tersisa setelah uji dibersihkan. Halaman: Ringkasan (4 KPI + 2 garis), Umum, Keuangan, Kinerja & Target, Rincian Angka. `npm test` 559 lulus (7 tes baru di `tests/rekomendasi.test.ts`), `tsc` bersih, build `EXIT=0`, bundel `index-D4iTvtCA.js`.

Catatan: rekomendasi ini sengaja TIDAK memanggil model. Hasilnya bisa diulang, tidak memakai kuota RAG, dan tetap jalan saat layanan model mati. Nama halaman diambil dari kategori dokumen.

## Rekomendasi AI sekarang benar-benar disusun model RAG (2026-11-10)

Versi pertama fitur ini memakai aturan tetap (skor butir + pola slot) dan user menolaknya: "ingin benar-benar buatan AI, jangan template". Versi yang berlaku sekarang menyerahkan keputusan isi kepada model di layanan RAG.

Alur:
1. `POST /api/dashboards/rekomendasi` membaca butir disetujui (sudah digabung lintas dokumen).
2. `katalogUntukAi()` meringkas butir jadi baris `id | nama | kategori | bentuk | puncak | akhir | chart yang boleh`. Katalog dipotong agar seluruh prompt di bawah 8000 karakter (`BATAS_KATALOG = 6200`).
3. `ragClient.rencanaDashboard(prompt, SKEMA_RENCANA, {kbId})` memanggil `/extract` dengan skema rencana `{judul, halaman:[{judul, kartu:[{id, chart}]}]}`.
4. `bacaRencana()` mengambil JSON dari jawaban model (tahan ```json dan kalimat pembuka), lalu `susunDariRencana()` memeriksa: id harus dikenal, chart harus ada di `bentukCocok` butir itu, tidak boleh duplikat. Angka tetap diambil dari butir asli.
5. Ukuran kartu ditentukan aplikasi, bukan model: halaman dengan ≥2 KPI memakai pola 4 KPI + hero 8x4 + dua pendamping 4x2; halaman lain memakai hero 7x4 + dua 5x2 + kartu lebar 6x2.

Temuan penting saat menyambung:
- `/query` TIDAK bisa dipakai sebagai perencana. Endpoint itu menjawab pertanyaan atas dokumen; diberi katalog butir ia membalas "Informasi tersebut tidak ditemukan dalam knowledge base".
- `/extract` dipakai sebagai perencana karena menerima `output_schema`; dengan skema rencana model mengembalikan halaman dan kartu sesuai katalog.
- Batas keras layanan RAG: field `query` maksimal 8000 karakter. Lewat dari itu jawabannya HTTP 422 `VALIDATION_ERROR` tanpa penjelasan; itulah sebab kegagalan pertama.
- Model sering meminta `kpi-kartu` untuk butir deret. `butirKeWidget` dengan id itu menghasilkan kartu tanpa angka (`kpi: undefined`), jadi `jadikanKpi()` menurunkan nilai dari titik terakhir yang terisi (bukan rata-rata) sebelum kartu dibuat.
- Tidak ada susunan cadangan dari aturan. Kalau model tidak menjawab, endpoint membalas 502 dan UI menyuruh mencoba lagi — supaya kanvas tidak pernah menampilkan hasil template yang menyamar sebagai AI.

Bukti (data nyata 546 butir, 2026-11-10): satu klik menghasilkan 5 halaman, 24 kartu, 0 pilihan AI dibuang. Halaman: Ringkasan (4 KPI: Pendapatan Target setahun, Realisasi bulan berjalan, anggaran Biaya Realisasi bulan berjalan, Tagihan Total Piutang; hero laba rugi Jan–Sep), Keuangan, Piutang, Operasional, Wilayah. Waktu 92 detik. `npm test` 557 lulus (5 tes baru di `tests/rekomendasiAi.test.ts`), `tsc` bersih, build `EXIT=0`, bundel `index-D4nSZzde.js`.

## Rekomendasi AI dikerjakan dua tahap: kanvas terbuka dulu, AI bekerja terlihat (2026-11-10)

Permintaan user: setelah tombol ditekan harus langsung pindah ke kanvas dan AI-nya terlihat sedang mengambil data apa.

Alur sekarang:
1. `POST /api/dashboards/rekomendasi` membuat dashboard kosong berstatus `menyusun` lalu membalas dalam ~0,4 detik. Pilih Data langsung memanggil `onSelesai`, jadi kanvas terbuka seketika.
2. Pekerjaan model berjalan di latar dan menulis kemajuannya ke dashboard yang sama: `ai.tahap` (`menyiapkan` → `katalog` → `memilih` → `menyusun`), `ai.pesan`, jumlah butir yang dikirim, ringkasan kategori, dan `ai.terpilih` yang bertambah tiap halaman selesai.
3. App menyegarkan dashboard tiap 1,5 detik selama `status === 'menyusun'`. Halaman muncul satu per satu (jeda 700 ms antar halaman) sehingga terlihat prosesnya.
4. `PanelAiMenyusun` di atas kanvas menampilkan tahap, pesan, hitungan detik, chip kategori (mis. umum 461, keuangan 83, kinerja 2), dan daftar "Data yang sudah diambil AI". Panel hilang saat status `siap`.
5. Kalau model gagal, status `gagal` + `ai.galat` tampil sebagai panel merah di kanvas dengan saran mencoba lagi — bukan dashboard kosong tanpa penjelasan.

Temuan: tahap `memilih` HARUS ditulis sebelum menunggu model. Versi pertama menulisnya sesudah, akibatnya panel berbunyi "membaca katalog" selama 35 detik padahal AI sudah lama memilih.

Bukti uji (2026-11-10): POST 0,38 detik (dashboard kosong, butir 546, kategori umum 461/keuangan 83/kinerja 2); panel menampilkan tahap `memilih` selama ~70 detik; lalu halaman 1–5 muncul; akhir: "Dashboard Manajemen Lengkap", 5 halaman — Ringkasan (4 KPI + garis + area), Pendapatan, Anggaran, Piutang, Area. `npm test` 557 lulus, `tsc` bersih, bundel `index-B4WtFPX1.js`.

## Keragaman chart pada Rekomendasi AI (2026-11-10)

Keluhan: "chartnya kurang bervariasi, apakah AI sudah diberi akses ke template chart?" Jawabannya: katalognya sudah ada, tetapi AI hanya melihat EMPAT id chart per butir, dan keempatnya selalu sama (batang mendatar, garis, area, titik). Tiga perbaikan:

1. **Daftar chart dikirim utuh.** `daftarChart()` mengirim 38 id + nama dari `CHART_DEFAULT` ke prompt, dan aturan prompt mengelompokkan bentuk: tren (garis-tren, area-gradasi, area-banding, bar-tumpuk, combo-batang-garis), komposisi (donat-tebal, donat-tipis, treemap-porsi, corong-pipeline, alur-tahap, radar-aspek), peringkat (bar-mendatar-peringkat, bar-kapsul, bar-tegak), progres, rincian.

2. **Satu butir, tiga bentuk (`varianButir`).** Butir spreadsheet menyimpan periode sebagai SERI, sehingga yang sah hanya bentuk multi-seri. Variant yang ditawarkan:
   - `id` apa adanya
   - `id#tren` — lima akun teratas jadi seri, periode jadi sumbu-x
   - `id#komposisi` — periode terakhir, delapan akun positif terbesar jadi potongan
   Dengan ini jumlah jenis chart yang terjangkau naik dari 5 menjadi 18.
   Baris katalog diurutkan per bentuk (`PREFERENSI`): komposisi menampilkan donat/treemap lebih dulu, tren menampilkan garis/area lebih dulu. Sebelum ini donat tidak pernah muncul karena terpotong di empat id pertama.

3. **Penjaga keragaman di server.** `susunDariRencana` membatasi: garis-tren/area-gradasi maksimal satu per halaman, satu jenis chart maksimal dua, dan satu KELUARGA bentuk (komposisi/tren/peringkat/angka/tabel) maksimal dua per halaman. Alternatif diambil dari yang sah untuk butir itu.

Tambahan tata letak: halaman berisi 1 kartu digabung ke halaman sebelumnya (maks 5 kartu); halaman 2 kartu memakai pola dua kartu besar 6×4; 3–4 kartu memakai slot hero.

Batas teknis yang tetap berlaku: layanan RAG menolak `query` di atas 8000 karakter, jadi katalog dipotong ke 4600 karakter (31 varian dari 546 butir) dan baris katalog dibuat rampats ~120 karakter.

Bukti uji (2026-11-10): tiga kali percobaan menghasilkan 7–9 jenis chart berbeda per dashboard; contoh terakhir 4 halaman, 11 kartu, tanpa halaman yang didominasi satu keluarga bentuk. `npm test` 559 lulus (7 tes di `tests/rekomendasiAi.test.ts`), `tsc` bersih.

## Kerapian tata letak Rekomendasi AI (2026-11-10, lanjutan)

Keluhan: "hasilnya kurang rapi dari generate ai". Penyebabnya ditemukan dari data dashboard, bukan dari tampilan: halaman bisa berisi SATU kartu selebar kanvas, halaman dua kartu hanya setinggi 4 baris sehingga separuh kanvas kosong, dan judul kartu tampil apa adanya (`RINCIAN`, `laba rugi jan-Sept`).

Perbaikan di `susunDariRencana`:

- Semua halaman kini setinggi ENAM baris grid (72 dari 72 sel terisi pada uji terakhir):
  - 1 kartu `12x6`, 2 kartu `6x6 + 6x6`, 3 kartu `7x6 + 5x3 + 5x3`, 4 kartu `2x2` (`6x3`), 5 kartu pola hero, 6 kartu hero + tiga kartu bawah.
- Halaman yang hanya berisi satu kartu tidak dibiarkan berdiri sendiri; kartunya dipindahkan ke halaman pertama yang masih lapang (maksimal enam kartu).
- `rapiJudul()` merapikan spasi dan mengubah judul serba kapital (`RINCIAN`) menjadi `Rincian`. Nama butir di database tidak diubah.

Bukti uji (2026-11-10): 3 halaman, isi 72/72 sel per halaman, judul `Total Target / Tahun`, `Laba rugi jan-Sept`, `Rincian`. `npm test` 560 lulus, `tsc` bersih.

Konsekuensi yang disadari: karena halaman tipis digabung, jumlah halaman turun (5 menjadi 3). Kalau ingin kembali 5 halaman, model harus mengisi 4-5 kartu per halaman sejak awal — belum konsisten.

## Responsif kanvas & perapian dashboard lama (2026-11-10)

Permintaan: "cek juga halaman dashboard lain karena masih belum rapi, dan saya ingin responsive di semua ukuran layar".

**Kanvas (`src/components/DashboardCanvas.tsx`)**

- `gridRow: span N` (bentang baris tetap) kini HANYA dipakai di layar >=1024px. Di bawah itu bentang baris diabaikan dan tinggi kartu ditentukan kelas min-height responsif: `min-h-[220px] sm:min-h-[260px] lg:min-h-[300px]` untuk chart, `min-h-[96px] sm:min-h-[110px]` untuk kartu angka. Sebelumnya kartu di ponsel/tablet bisa jadi sangat tinggi atau sangat pendek karena memakai satuan baris tetap 60px.
- Baris KPI: 1 kolom di bawah 640px, 2 kolom 640-1023px, dan dibagi rata sebanyak jumlah KPI di atas 1024px (sebelumnya langsung 2 kolom di semua ukuran kecil, sehingga angka terpotong di ponsel).
- Jarak grid responsif: `gap-3 sm:gap-4`.
- Grid utama tetap 1 kolom (ponsel), 6 kolom (tablet), 12 kolom (desktop).

**Perapian dashboard lama**

`tataRapiHalaman()` di `rekomendasiAi.ts` dijadikan fungsi tersendiri supaya bisa dipakai generator dan skrip perbaikan. Skrip `scripts/rapikan-halaman-ai.ts` merapikan dashboard yang halamannya masih format lama (tinggi kurang dari enam baris) atau berisi satu kartu. Jalankan `npx tsx scripts/rapikan-halaman-ai.ts --uji` untuk melihat rencana, tanpa `--uji` untuk menyimpan.

Hasil: `dash-1794302232848` dirapikan dari 5 halaman (satu halaman berisi satu kartu, tinggi 4 baris) menjadi 4 halaman, semuanya tinggi 6 baris dan terisi 72/72 sel; jumlah kartu tetap 13, tidak ada yang hilang.

Tes: `tests/rekomendasiAi.test.ts` 8 tes (termasuk tataRapiHalaman: halaman satu kartu digabung, tidak ada kartu hilang, tinggi 6 baris, 72 sel terisi). Total `npm test` 560 lulus. Bundel `index-B7bOnFpU.js`.


## Responsif kanvas: akar masalah & pagar chart (2026-11-10, lanjutan)

Gejala: kartu bertumpuk dan grafik terpotong di layar kecil, meski breakpoint sudah diubah.

Akar masalah (terukur di browser, bukan dugaan):

1. Di luar mode satu halaman, grid memaksa `gridAutoRows: 60px` sementara tiap kartu
   bertinggi minimum 220-300px. Baris 60px membuat kartu meluber ke baris berikutnya,
   jadi kartu tampak saling menimpa (top 414, 490, 566 dengan tinggi 220).
2. `gridRow: span N` masih dipasang walau baris grid tidak dikendalikan.
3. `latihan` layar: `layarLebar` hanya diperbarui di efek yang berhenti bila mode satu
   halaman tidak aktif, sehingga jendela yang dikecilkan tetap memakai tata letak desktop.
4. Grafik corong (`corong-pipeline`) memakai baris setinggi isi; 14 tahap meluber 24-100px
   keluar kartu sehingga baris terakhir tampak terpotong.

Perbaikan:

- `DashboardCanvas.tsx`: `span` dan `gridTemplateRows` hanya dipakai saat mode satu halaman
  (>=1280px). Di luar itu baris tumbuh mengikuti isi, tinggi dari `min-h` (220/260/300px).
  Pemantau lebar jendela selalu aktif; KPI 1/2/3/semua kolom pada <640/640/1024/1280.
- `src/services/chart/rapikanUkuran.ts` (baru): satu fungsi penyesuai opsi ECharts untuk
  SEMUA 38 chart. Kartu sempit: legenda disembunyikan, huruf sumbu 9px, label panjang
  dipotong, `containLabel` selalu aktif, label bagian hanya muncul bila kartu lapang,
  `labelLayout.hideOverlap` di semua seri. `ChartEcharts` memanggilnya saat gambar pertama
  dan setiap ukuran kartu berubah (ResizeObserver), bukan hanya `resize()`.
- `WidgetChart.tsx`: baris corong berbagi tinggi sama rata (`flex-1 min-h-0`) sehingga
  berapa pun tahapnya tidak meluber.
- `WidgetCard.tsx`: badan kartu `overflow-y-auto` sebagai jaring terakhir.
- `tests/rapikanUkuran.test.ts`: 6 tes pagar. Total tes 566 lulus.

Bukti (bundel `index-BVyLtTJE.js`): dua dashboard, 5 halaman, lebar 1920/1440/1024/768/430/360
semuanya `tabrakan 0`, `luber 0`, `gulirX = lebar layar`.


## Chart rapat: juah kedua (2026-11-10, lanjutan)

Ditambah setelah laporan user pada halaman Wilayah (1280px):

- **Jalur ECharts ada dua.** `ChartEcharts.tsx` dan `WidgetChart.tsx` sama-sama memanggil
  `setOption`. Perbaikan ukuran awalnya hanya masuk ke yang pertama, sehingga chart katalog
  (mis. `bar-mendatar-peringkat`) tetap menumpuk labelnya. Sekarang keduanya memakai
  `rapikanUntukUkuran()` dan menggambar ulang saat ukuran kartu berubah.
- **Kategori yang tidak muat** (15 akun, kartu 188px) diberi `dataZoom` dalam: yang tampil
  hanya baris yang muat (4-7 baris), sisanya digulir dengan roda mouse di dalam kartu.
  Sebelumnya 15 label ditumpuk sampai tak terbaca.
- **Treemap**: nama panjang dipotong mengikuti lebar kartu, `overflow: truncate`,
  lebar label dibatasi. Teks tidak keluar petak lagi.
- **`kpi-strip`**: grid dipaksa `shrink-0` dengan 4 kolom, sehingga petak meluber di kartu
  sempit. Sekarang `auto-fit minmax(6.5em, 1fr)`.

Tes pagar: `tests/rapikanUkuran.test.ts` 8 tes (termasuk dataZoom dan pemotongan nama).
Total 568 tes lulus, bundel `index-B7VajvUC.js`.

Bukti: kartu JATIM 1280px turun dari 15 label bertumpuk menjadi 4 baris terbaca; kartu PADANG
(treemap) tidak ada teks keluar petak; kanvas tetap di dalam kartu pada 1920/1024/430.


## Bobot huruf petak treemap (2026-11-10)

Petak `treemap-porsi` memakai `fontWeight: 700` untuk nama dan 500 untuk nilai, sehingga teks
putih di atas warna pekat terbaca berat. Diubah ke 400 dengan keluarga huruf
`Segoe UI, system-ui, -apple-system, Roboto, sans-serif` (Arial bawaan ECharts lebih tebal di
layar). Bukti: kerapatan piksel putih pada kotak teks turun 1804 -> 1649 (-9%).
Label tidak lagi disembunyikan di kartu pendek (`show: !sempit`, sebelumnya `!(sempit||pendek)`)
karena sempat hilang sama sekali. Tes pagar baru menjaga bobot label petak <= 400.


## Mode Rekomendasi AI: Cepat / Seimbang / Mendalam (2026-11-10)

Tombol Rekomendasi AI sekarang membuka menu tiga rasa, bukan satu tombol:

- **Cepat** (30-45 dtk): katalog 1600 karakter, maks 40 varian, 2-3 halaman, 4 kartu/halaman.
- **Seimbang** (1-2 mnt): seperti sebelumnya, katalog 4600 karakter, 4-5 halaman.
- **Mendalam** (2-4 mnt): dua putaran model. Putaran 1 menyusun halaman inti, putaran 2
  menerima varian yang belum terpakai dan menambah halaman lanjutan. Target 6-8 halaman.

Berkas yang berubah: `rekomendasiAi.ts` (MODE_REKO, `katalogUntukAi(daftar, maks, batas)`,
`buatPrompt(..., mode, lanjutan)`), `server.ts` (`mode` di body, profil, putaran lanjutan,
`dashboard.ai.mode`), `PilihDataPage.tsx` (menu tiga mode), `types/index.ts`.

Halaman ditulis satu per satu lewat `tulisHalaman()`, jadi pada mode mendalam halaman putaran
pertama muncul dulu; putaran kedua menyusul. Gagal putaran dua tidak membatalkan putaran satu.

Hasil uji nyata (dashboard sungguhan, bukan data contoh):

    cepat      2 halaman,  5 kartu
    seimbang   4 halaman, 13 kartu
    mendalam   8 halaman, 21 kartu

Dashboard percobaan sudah dihapus; sisa 2 dashboard milik pengguna. Tes 572 lulus.

Pemilih mode memakai **modal**, bukan dropdown: overlay gelap, kartu `max-w-md`, tiga pilihan
berikut keterangan waktu, tombol Batal, tutup dengan Escape atau klik latar. Alasan: tiga
pilihan dengan keterangan tidak muat di menu sempit di samping tombol Buat dashboard.


## Template kosong: sebab yang sebenarnya (2026-11-10)

Keluhan: "pakai template, banyak kartu kosong". Diukur pada entri pratinjau nyata:

    keuangan-sdm   60 kartu   terisi 3    kosong 57  =  habis waktu 48, tidak ada di dokumen 9
    outsourcing    58 kartu   terisi 1    kosong 57  =  habis waktu 49, tidak ada di dokumen 8
    marketing      68 kartu   terisi 4    kosong 64  =  habis waktu 57, tidak ada di dokumen 7

Jadi 90 persen "kosong" itu BUKAN data tidak ada, melainkan pengisian belum selesai:
jatah 15 menit dengan 2 kartu serentak, sementara deck punya 58-78 kartu.

Perbaikan:

- `WidgetSpec.dataTertunda` membedakan "belum selesai diisi" dari "tidak ada di dokumen".
  `kosongkan(w, alasan, tertunda)`; `kerangka()` menghapus tanda saat kartu terisi.
- `isiTemplateDariRag` mengembalikan `tertunda`; kartu berstatus `sibuk` (waktu habis /
  429) ditandai tertunda, bukan "indikator tidak ditemukan".
- `gudangPratinjau`: entri menyimpan `tertunda`; status hanya `siap` bila tertunda 0;
  `masihBerlaku` menolak entri bertanda tertunda.
- `server.ts`: anggaran 45 menit, 4 kartu serentak, pengisian BERTAHAP sampai 4 putaran
  yang hanya mengerjakan kartu tertunda; melanjutkan dari widget entri sebelumnya.
- Endpoint `dari-template` menolak dengan 409 bila masih ada kartu tertunda, menyebut
  "X dari N kartu terisi, Y sedang diisi".
- Galeri: `/api/templates/status` mengirim `terisi`, `kosong`, `tertunda`; kartu template
  menampilkan "3/60 cocok", header "X dari N indikator cocok dengan dokumen Anda".
- Kanvas: kartu tertunda menampilkan spinner "Sedang diisi dari dokumen" + "Angka menyusul
  otomatis", bukan "Belum ada di dokumen".
- `VERSI_PEMETAAN` naik ke `filter-2` supaya entri lama (yang berisi puluhan kartu kosong
  hasil kebijakan lama) otomatis diisi ulang, tidak terus ditawarkan sebagai siap.

Pagar: `tests/templateTertunda.test.ts` (3 tes) mengunci bahwa kehabisan waktu tidak pernah
dilaporkan sebagai "tidak ditemukan", bahwa pengisian lanjutan membersihkan tanda tertunda,
dan bahwa entri bertanda tertunda tidak dianggap siap. Total 575 tes lulus.


## Mode Ultra (Rekomendasi AI)

Mode keempat di modal: Cepat, Seimbang, Mendalam, Ultra.

    ultra   batasKatalog 4600 char   maksVarian 160   halaman 10-14
            kartuMaks 6              putaran 3         perkiraan 8-12 menit

Katalog tidak bisa diperpanjang (layanan RAG menolak prompt >8000 karakter), jadi isi
tambahan datang dari PUTARAN: tiap putaran hanya menerima varian yang belum terpakai,
sehingga halaman bertambah tanpa topik kembar. `buatPrompt(..., mode, lanjutan, putaranKe)`
menulis "PUTARAN LANJUTAN n dari N".

Loop putaran di `server.ts` berhenti sendiri bila: varian habis, model hanya mengulang
judul yang sudah ada, atau satu putaran gagal - halaman yang sudah jadi tetap dipakai.

Uji nyata mode ultra: 14 halaman, 42 kartu, selesai sekitar 4,5 menit (status siap).
Dashboard uji dihapus lagi setelah pengukuran.

## Fitur Alert dan Ambang Batas dihapus (2026-11-11)

Permintaan pemilik: hapus seluruh fitur ambang batas di Admin instansi.

- Dihapus: tab "Ambang & Alert" di Admin (`adminTabs.ts`, blok `Admin.tsx`), `AlertsModal.tsx`, state aturan dan evaluasi di `App.tsx`, route `/api/alerts*` di `server.ts`, `src/services/alerts.ts`, koleksi `alertRules` di `inMemoryDb.ts` dan `mysqlStore.ts`, tipe `AlertRule`, dan `scripts/qa-alert-email.ts`.
- Tetap: kotak masuk Notifikasi (`AlertsPage.tsx` kini hanya Notifikasi, view `alerts` dan lonceng sidebar tetap) karena reset password dan permintaan data menulis notifikasi. Mailer tetap karena dipakai reset password.
- Data: 5 aturan lama dicadangkan ke `data/cadangan-alert.json`, lalu dihapus dari `data/db.json` dan MySQL (`baris`, `collections`).
- `/api/alerts` kini 404, `/api/notifications` 200.
- Skrip probe/e2e (mis. `scripts/e2e-peran.mjs`) masih memuat `alertRules` di objek seed. Tidak berbahaya, dibiarkan.
- Tes `chartMatriks.test.ts` disesuaikan ke aturan dua desimal: `ringkasSumbu(2059000000000)` = `2,06 T`.

## Fitur Jejak Audit dihapus (2026-11-11)

Atas permintaan pengguna, cakupan seluruhnya.
- UI: menu sidebar Jejak Audit, `AuditLogPage.tsx`, view `audit` di `App.tsx` (hash `#/v/audit` jatuh ke workspace), tab `audit` di `adminTabs.ts`, blok tab dan kartu aktivitas di `Admin.tsx`.
- Server: route `/api/audit-logs` (kini 404), `auditLogsCount` di statistik, semua pemanggilan `addAuditLog`. Dihapus `src/services/admin/audit.ts` dan `tests/auditSaring.test.ts`.
- Store: `auditLogs` dan helpernya di `inMemoryDb.ts` dan `mysqlStore.ts`, tipe `AuditLog`.
- Data: 795 log dicadangkan ke `data/cadangan-audit.json` dan `data/cadangan-audit.sql`, lalu `auditLogs` dibuang dari `db.json` dan tabel `audit_log` di-DROP. Setelah boot ulang tabel tidak muncul lagi.
- Catatan lama di atas yang menyebut audit log (tautan bagikan, rekomendasi, analisis otomatis) adalah riwayat dan tidak berlaku lagi.
- Hasil: tsc 0, tes 561/561, build sukses.

## Judul grup sidebar "Sistem & Tata Kelola" dihapus (2026-11-11)

Setelah Jejak Audit dihapus, grup itu hanya berisi Panel Admin, jadi judul grupnya dibuang atas permintaan pengguna. Panel Admin (khusus admin) tetap di posisinya, langsung dengan kepala "Panel Admin". Jangan kembalikan judul grup itu.

## Sidebar: section Data & Dokumen, Template Chart khusus admin (2026-11-11)

- Permintaan Data (Kotak Masuk untuk admin) dan Repositori Dokumen berada di SATU section "Data & Dokumen" di `Sidebar.tsx`. Jangan dipisah lagi.
- Section "Referensi" berisi Template Dashboard (semua peran) dan Template Chart (khusus admin).
- Template Chart khusus admin: `App.tsx` hanya mengirim `onOpenChartGallery` untuk admin, dan view `charts` milik non-admin jatuh ke workspace.
- Template Dashboard sempat dibuat khusus admin lalu dikembalikan atas permintaan pengguna ("pertahankan saja di role user"). Route `/api/templates/*` dan `POST /api/dashboards/dari-template` tetap terbuka untuk semua peran yang login.
- `PilihCaraBuat.tsx`: kartu "Dari template" hanya tampil bila `onPilihTemplate` dikirim (saat ini selalu dikirim).

## Asisten: prompt terhapus dan usulan gagal 502 (2026-11-11)

- Gejala: prompt yang dikirim lewat panel Asisten hilang dari layar, tanpa jawaban.
- Penyebab UI: efek pemuat riwayat di `ChatPanel.tsx` bergantung pada `isStreaming`. Setiap permintaan selesai, efek berjalan lagi, mengosongkan pesan, lalu memuat riwayat server. Jalur usulan (`/api/usulan/dari-chat`) tidak menyimpan pesan di server, jadi prompt dan pesan galatnya ikut lenyap.
- Perbaikan UI: `kunciRiwayatRef` (`dashboardId|tenantId`). Pesan hanya dikosongkan bila kunci berganti atau panel ditutup. Riwayat server hanya menimpa bila tidak lebih pendek dari lokal (berlaku untuk chat dashboard dan chat umum).
- Penyebab server: prompt usulan memuat sampai 40 butir utuh dan bisa melewati batas `query` 8000 karakter, dijawab RAG 422 lalu route 502.
- Perbaikan server: butir dimasukkan sampai anggaran `ANGGARAN_BUTIR` (7500 dikurangi teks tetap, kartu, perintah) habis.
- Catatan alat: heredoc bash di mesin ini memangkas backslash ganda menjadi tunggal, jadi skrip patch Python yang mencari teks berisi backslash (misalnya join newline) gagal cocok. Bangun backslash dengan chr(92).

## Saran pertanyaan Asisten dari data instansi (2026-11-11)

- Saran lama di `ChatPanel.tsx` tertulis tetap ("Berapa total aset ...", "Bagaimana pertumbuhan laba bersih tahun ini?"). Di Yayasan Pendidikan Telkom istilah itu tidak ada di dokumen (yang ada "laba rugi jan-Sept" dari Anggaran 2026 FIX), jadi asisten menjawab "tidak menemukan" walau sistem sehat.
- Kini `src/services/chat/saranPertanyaan.ts` menyusun maksimal 4 saran dari butir `status=disetujui`, bergiliran per kategori. Kalimat ikut bentuk data: angka "Berapa <nama> <periode>?", deret "Bagaimana tren <nama>?", tabel "Tampilkan rincian <nama>". Nama di atas 48 karakter, duplikat, dan "total 0" dilewati.
- Tanpa butir disetujui atau saat gagal memuat: `SARAN_UMUM` (dokumen tersedia, indikator kinerja utama, ringkas dokumen terbaru). Jangan kembalikan saran berisi istilah keuangan tertentu.
- ChatPanel mengambil `/api/butir-data?status=disetujui&tenantId=` setiap panel dibuka atau instansi berganti. Untuk peran pengguna, endpoint itu hanya mengembalikan butir dari permintaan miliknya, jadi saran pengguna bisa jatuh ke `SARAN_UMUM`.
- Tes: `tests/saranPertanyaan.test.ts` (4 tes).

- **Dihapus 2026-11-11 (Fase 17), permintaan pemilik**: baris saran pertanyaan dan keterangan "Halaman ... ikut terbaca" di panel Asisten. `saranPertanyaan.ts` dan tesnya ikut dihapus. Jangan pasang kembali tanpa permintaan.

## Usulan Asisten: "sudah berisi 9 kartu" padahal halaman 6 kartu (2026-11-11)

- Server SUDAH memakai halaman yang terbuka (`halamanAktifId` dari `App.tsx`, dibaca `halamanDari`). Bukti: dashboard `dash-1794355012231`, halaman aktif `hlm-1` Ringkasan berisi 6 kartu.
- Penyebab: model mengusulkan 4 kartu baru. `terapkanPerubahan` menambah satu per satu, gagal di kartu ke-4, lalu pesannya menyebut jumlah sementara (9) seolah jumlah halaman.
- Perbaikan:
  - Prompt `/api/usulan/dari-chat` menyebut jumlah kartu, batas `MAKS_WIDGET_HALAMAN` (9), dan sisa ruang.
  - `pangkasTambahan()` di `usulan.ts` membuang kartu baru yang melewati sisa ruang (kartu yang dihapus dalam usulan yang sama dihitung sebagai ruang). Jumlah yang dibuang dikirim sebagai `dipangkas`. Ditolak 409 hanya bila tidak ada perubahan yang tersisa.
  - Respons membawa `judulHalaman`. `ChatPanel.tsx` mengawali balasan usulan dan galat dengan `Halaman "<judul>":` dan menyebut jumlah kartu setelah diterapkan.
  - Pesan batas di `terapkanPerubahan` kini menyebut jumlah kartu asli halaman.
- Tes: 2 tes `pangkasTambahan` di `tests/usulanHalaman.test.ts`. Tes lama mencocokkan `/batas 9|sudah berisi/`, jadi pesan batas wajib tetap memuat "(batas N)".

## README onboarding rekan pengembang (2026-11-11)

- `README.md` ditulis ulang untuk rekan baru: prasyarat (Node 22+, MySQL opsional), clone, `.env`, mode penyimpanan (MySQL dibuat otomatis, fallback `data/db.json`), `npm run dev`, akun seed per peran, RAG diminta ke pemilik, data contoh lewat `npm run restore`, alur kontribusi lewat branch + PR, peta kode, masalah umum.
- Sengaja TIDAK memuat sandi, URL/API Key RAG, IP cermin MySQL, atau data instansi. Sandi akun seed hanya dirujuk ke `.env.example` dan `SEED_PASSWORDS`.
- Fakta yang dipakai: Konfigurasi RAG hanya untuk `superadmin` (`adminTabs.ts`), akun seed `admin.aiones@aionesboard.id` (superadmin), `admin@gmail.com` (admin), `user@gmail.com` (pengguna). Restore hanya untuk mode MySQL.

## Garis tren sampai ujung chart (2026-11-11)

- Keluhan: di kanvas, garis tren (garis-tren, area-gradasi, area-banding) berhenti sebelum tepi kanan chart.
- Penyebab: `grid.right` lebar (14 sampai 26) ditambah label kategori terakhir yang berada di tengah titik ujung, sehingga `containLabel` menyisakan setengah lebar label.
- Perbaikan: helper `sumbuGaris` di `src/services/chart/pembangunOpsi.ts` (boundaryGap false, `alignMinLabel: 'left'`, `alignMaxLabel: 'right'`), `grid.right` 6 (area gradasi 8 untuk titik akhir). `areaRingkas` di `varianPijar.ts` ikut. Grafik garis baru wajib memakai `sumbuGaris`, bukan `sumbuKategori` + boundaryGap.
- Garis tren di atas grafik batang (`barSorot` dengan `g.garisTren`) sengaja tidak diubah: titiknya harus tetap di tengah batang.

## Kolom bulan berjudul tanggal Excel (2026-11-11)

- Keluhan: kartu "Laba rugi jan-Sept" (dokumen Anggaran 2026 FIX) hanya sampai Okt/Nov, padahal lembarnya punya kolom Desember.
- Penyebab: judul kolom M sampai Q di baris 4 tersimpan sebagai tanggal Excel (37226, 37591, ... format `mmm-yy`, tampil "Dec-01".."Dec-05"), bukan teks. `POLA_BULAN` di `butirDariKolomLembar` hanya membaca teks, jadi kolom Des dilewati. Isi kolom Nov dan Des di dokumen memang 0.
- Perbaikan: `bulanDariSeri()` di `src/services/analisis/tanggalSerial.ts`. Judul angka seri dibaca sebagai bulan hanya di baris judul yang sudah memuat minimal 3 bulan teks. Bulan kembar (lima kolom Des) diambil kolom pertamanya, sisanya tetap dilewati. Tes `tests/bulanDariSeri.test.ts`.
- Butir lama di MySQL baru berubah setelah Ulang analisis dokumen. Kartu dashboard menyimpan salinan data, jadi kartu lama harus disusun ulang dari Pilih Data.

## Chart responsif selalu menampilkan semua data (2026-11-11)

- Keluhan: kartu yang sama tampil sampai Des di kartu lebar, tetapi terpotong di Okt saat kartunya lebih sempit. Chart batang pengadaan juga hanya menggambar sebagian.
- Penyebab: `src/services/chart/rapikanUkuran.ts` memasang `dataZoom` dalam bila jumlah kategori melebihi `(lebar-96)/46` (sumbu X) atau `(tinggi-56)/18` (sumbu Y). Sisanya hanya bisa digulir dengan roda mouse, dan pengguna menganggap datanya hilang.
- Keputusan pemilik aplikasi: chart wajib menampilkan semua data di ukuran berapa pun. `dataZoom` otomatis dihapus. Label yang tidak muat dijarangkan `hideOverlap`. Jangan pasang kembali pemotongan atau gulir data di dalam kartu.

## Kartu deck kosong tampil dengan angka contoh berlabel (2026-11-11)

- Keluhan: chart template Keuangan & SDM kosong. Sebab: instansi uji hanya punya dokumen Piutang, Marketing, Tim Pengadaan, Anggaran 2026 FIX, Sipil SPM, tanpa dokumen SDM, jadi kartu SDM tidak akan pernah terisi. Sebagian kartu keuangan kosong karena waktu pengisian habis.
- Keputusan pemilik aplikasi: kartu kosong tampil penuh dengan ANGKA CONTOH template, wajib berlabel. Di `src/components/referensi/DashboardBagian.tsx`, `kartuContoh()` mencari kartu template berjudul sama di halaman itu (id kartu dibuat ulang saat disalin, jadi dicocokkan lewat judul). Kartu digambar opacity 0.6 + lencana "Angka contoh · belum ada di dokumen" (atau "· sedang diisi" bila `dataTertunda`), dan panel sumber dokumen dimatikan.
- Data tersimpan tidak berubah: `dataKosong` tetap true, jadi hitungan terisi/kosong, gerbang 409, dan pengisian ulang tetap jalan. Angka asli otomatis menggantikan contoh begitu terisi.
- Berlaku untuk semua template deck (galeri dan dashboard tersimpan), tidak berlaku untuk kanvas `WidgetCard` biasa.

## Halaman 1 deck Keuangan & SDM berisi chart (2026-11-11)

- Permintaan: tambahkan chart yang cocok di halaman Ringkasan Eksekutif yang tadinya hanya 8 KPI.
- Susunan: 8 KPI lebar 2 (blok 4 x 2 di 8 kolom kiri) + chart `area-banding` "Pendapatan vs Biaya Operasional" (lebar 4, tinggi 6) di kanan. Halaman tetap 6 baris grid sehingga tinggi slide sama dengan halaman lain.
- Urutan kartu menentukan posisi: chart ditaruh setelah KPI ke-4. Kalau dipindah ke akhir, grid menaruhnya di bawah KPI dan halaman melar.
- Angka contoh bulanan menjumlah ke KPI (pendapatan 48,6, biaya operasional 31,2 miliar).
- Menyisipkan kartu menggeser id `tpl-bagian-ksdm-n` kartu sesudahnya dan mengubah tanda template, jadi pratinjau template diisi ulang dari dokumen. Dashboard yang sudah tersimpan tidak ikut berubah.

## Presentasi deck mengisi layar + chart beragam di halaman 1 (2026-11-11)

- Keluhan: mode presentasi menyisakan ruang kosong di bawah, dan chart diminta beragam ("jangan itu itu aja").
- `DashboardBagian.tsx`: di mode `penuh` baris grid `minmax(50px, 1fr)`, jadi kartu melar mengisi tinggi layar. Galeri tetap 50px per baris.
- Halaman 1 deck Keuangan & SDM ditambah baris bawah: `air-terjun` "Dari Pendapatan ke EBITDA" (48,6 - 18,4 - 12,8 - 3,2 = 14,2), `treemap-porsi` "Pendapatan per Lini Usaha" (total 48,6), `cincin-progres` "Realisasi Anggaran" 96,4%. Ketiga jenis ini belum dipakai di halaman lain deck ini.
- Akibat: halaman 1 jadi 10 baris grid, lebih tinggi dari halaman lain di galeri (aturan lama "maks 6 baris" dilanggar atas permintaan pemilik aplikasi).
- Halaman 2 Kinerja Keuangan (2026-11-11) ditambah baris bawah: `garis-tren` Tren Margin (EBITDA/pendapatan 28,6 sampai 30,0%, laba bersih 17,0 sampai 21,0%), `bar-tumpuk` Struktur Beban Usaha (2025 = 30,4, 2026 = 31,2), `bar-kapsul` Laba Bersih per Triwulan (total 9,8). Aturan lanjutan per halaman: pakai jenis chart yang belum ada di deck, dan jangan mengulang indikator halaman lain.
- Halaman 3 Arus Kas & Piutang (2026-11-11): 6 KPI satu baris lebar 2, lalu `area-gradasi` Arus Kas Bersih per Bulan (5 kolom), `donat-tipis` Umur Piutang (3 kolom), `bar-mendatar-peringkat` Piutang per Lini Usaha (4 kolom), lalu narasi. Jenis chart yang sudah terpakai di deck sampai sini: alur-tahap, area-banding, bar-tegak-target, combo-batang-garis, donat-tebal, air-terjun, treemap-porsi, cincin-progres, garis-tren, bar-tumpuk, bar-kapsul, area-gradasi, donat-tipis, bar-mendatar-peringkat.
- Halaman 4 Pengendalian Biaya (2026-11-11): baris bawah `bar-mendatar-target` Serapan Anggaran per Pos, `peta-panas` Biaya Non-Payroll per Triwulan (payroll dikeluarkan supaya warna pos lain tidak seragam), `radar-aspek` Skor Kendali Biaya. Jenis tersisa yang belum dipakai deck: bar-tegak, bar-tegak-sorot, scatter-gelembung, titik-bersumbu, gauge-target, gauge-kesehatan, sankey-alur, corong-pipeline, daftar-progres, progres-target, kotak-sebaran, jadwal-gantt. Catatan: tabel halaman 4 menjumlah 27,4 miliar, sedangkan biaya operasional KPI 31,2 miliar (selisih bawaan template lama, belum diselaraskan).
- Halaman 5 Human Capital (2026-11-11): 8 KPI lebar 2 + `bar-tegak-sorot` Pegawai per Unit Kerja (Operasional 142, Pemasaran 52, Keuangan 46, Umum 42, SDM 38 = 320), baris bawah `daftar-progres` Pemenuhan Formasi (formasi 358 = 320 + 38), `scatter-gelembung` Turnover vs Jumlah Pegawai (tertimbang 6,8%, biaya SDM 18,4), `gauge-kesehatan` Indeks Engagement 4,1. Jenis tersisa: bar-tegak, titik-bersumbu, gauge-target, sankey-alur, corong-pipeline, progres-target, kotak-sebaran, jadwal-gantt.
- Halaman 6 Rekrutmen & Talenta (2026-11-11): `alur-tahap` (w7) + `sankey-alur` Sumber Kandidat ke Hasil (format kategori "asal > tujuan"), 4 KPI, `titik-bersumbu` Time to Fill per Jabatan, `progres-target` Kesiapan Suksesi (lewat `k.kartu('kpi', ..., { kpi: { targets } })`). Jenis tersisa: bar-tegak, gauge-target, corong-pipeline, kotak-sebaran (butuh `d.kotak`), jadwal-gantt.
- Halaman 7 Payroll & Benefit (2026-11-11): baris bawah `bar-tegak` Realisasi Benefit (tunjangan 2.340, BPJS 1.180, overtime 620 juta), `kotak-sebaran` Sebaran Gaji per Golongan (data lewat `chart.boxRaw`, larik sampel per golongan, `WidgetRenderer` menghitung kuartilnya), `gauge-target` Akurasi Payroll 99,2%. Jenis yang tersisa belum dipakai: corong-pipeline dan jadwal-gantt. Halaman 8 dan seterusnya terpaksa memakai ulang jenis chart.
- Perbaikan temuan E2E Semua Dashboard (2026-11-11, plan `2026-11-11_perbaikan-temuan-e2e-workspace.md`):
  - `handleCreateDashboard` tidak lagi gagal diam. Galat masuk `galatDashboard`, lalu kembali ke daftar.
  - Workspace tanpa dashboard terbuka menulis "Belum ada dashboard yang dibuka" dan memberi tombol Semua Dashboard (prop `tanpaDashboard` dan `onLihatSemua` di DashboardCanvas).
  - Tombol ikon kartu jadi 40x40 di ponsel, dan Hapus diberi jarak. Bilah aksi `flex-wrap`, label `whitespace-nowrap`.
  - Nilai Sektor `text-sm` di ponsel dan boleh pindah baris.
  - Modal Duplikat dan Hapus menghitung `semuaWidget`. Chip Tabel kartu juga.
  - Cabut tautan minta konfirmasi sebaris.
  - `hashchange` diikuti.
- Halaman 8 Kinerja & Pengembangan (2026-11-11): 6 KPI lebar 2, `jadwal-gantt` (data lewat `gantt.tasks`, tanggal ISO, progres 0-100, disalin `dashboardTemplates.ts`), `corong-pipeline` Pipeline Kaderisasi (90 > 62 > 36 > 22 > 6), `combo-batang-garis` Pelatihan & Sertifikasi (sumbu kedua untuk garis), `donat-tebal` Sebaran Nilai Kinerja. Semua jenis katalog kini sudah terpakai. Halaman berikutnya memakai ulang jenis yang tidak ada di halaman tetangga.
- Halaman 9 Tata Kelola & Kepatuhan (2026-11-11): di bawah kartu poin Financial Control, HR Compliance, dan Risk Management ditambahkan `bar-tumpuk` Tindak Lanjut Temuan Audit (selesai/proses/terbuka), `radar-aspek` Skor Kepatuhan SDM (aspek = butir HR Compliance), `scatter-gelembung` Peta Risiko (piutang macet 800 juta = umur > 90 hari di halaman 3). Aturan pakai ulang: jenis tidak boleh ada di halaman tetangga. `strip-os` belum dipakai karena widget hanya meneruskan satu seri (tanpa delta dan deret kecil).
- Halaman 10 Isu Utama (2026-11-11): Issue Board tetap selebar halaman, baris bawah `papan-isu` Status Isu (High = Critical, Medium = Perlu perhatian, plus 2 isu Terkendali), `daftar-progres` Progres Tindak Lanjut per isu, `garis-tren` Isu Terbuka Jul-Des (9 turun ke 5 = isi Issue Board). Jenis katalog yang masih belum dipakai deck: `strip-os` dan `kpi-strip`.
- Halaman 11 Program Kerja (2026-11-11): di bawah Program Keuangan `air-terjun` Dampak Program ke Arus Kas 2027 (awal 6,4 = arus kas bersih halaman 3, akhir 8,4), di bawah Program SDM `bar-mendatar-target` Sasaran Program SDM 2027 (formasi 89,4%, review 96%, suksesi 60%, capai target 88% dari halaman sebelumnya). Halaman 12 KPI 2027 harus memakai target yang sama (formasi 95, HR digital 70, review 100, suksesi 80, capai target 90, arus kas 8,4).
- Halaman 12 KPI 2027 (2026-11-11): di bawah 8 kartu sasaran `bar-mendatar-peringkat` Jarak ke Target 2027 (capaian 2026 / target, sasaran "≤" pakai target / capaian), `area-banding` Pendapatan per Triwulan (2026 = 48,6, target 2027 = 53,5), `gauge-target` Training Completion 78%. Catatan: kartu sasaran Margin EBITDA 29,2% sedangkan tren margin halaman 2 berakhir 30,0% (bawaan lama, belum diselaraskan).
- Halaman 13 Penutup (2026-11-11): di bawah KPI Keuangan Sehat, SDM Kuat, dan Operasional Efisien ditambahkan `gauge-kesehatan` Skor Kesehatan Keuangan 4,2, `treemap-porsi` Komposisi Pegawai per Unit (unit halaman 5), `bar-tumpuk` Status Kegiatan Program Kerja (66/75 = 88%). Catatan: KPI SDM Kuat "formasi terisi 92,6%" tidak cocok dengan halaman 5 (320/358 = 89,4%), bawaan lama dan belum diselaraskan.

### Chart deck Procurement Meeting (2026-11-11)
Ke-14 halaman `templateProcurement.ts` diisi chart. Jenis yang sama tidak muncul di halaman bersebelahan, dan tiap halaman pas 7 baris grid. Tiga jenis yang sebelumnya belum dipakai di deck ini (bar-mendatar-target, bar-tumpuk, corong-pipeline) masuk di halaman 13 dan 14. Angka contoh diturunkan dari angka lama, antara lain: per bulan menjumlah ke per kuartal (118,7), harga acuan 128,4 = kontrak + saving, saving per kategori 9,7, arus vendor 66 ke 63, paket terlambat 34, dan paket kritis 8. Plan: `.hermes/plans/2026-11-11_chart-deck-procurement.md`.

### Perbaikan E2E Pilih Data (2026-11-11)
`PilihDataPage.tsx`: helper `pesanGalat` mengganti galat jaringan "Failed to fetch" dengan pesan Indonesia berpetunjuk (dipakai di muat data, analisis ulang, buat dashboard, rekomendasi AI). Target sentuh di bawah `lg` minimal 44 px (`min-h-11`) untuk chip kategori, tab mini, tombol Halaman, Rekomendasi AI, Buat dashboard, Tambahkan chart terkait, dan Tambah semua. Header kategori kini `flex-wrap` dan tautan Tambah semua turun ke baris sendiri di bawah `sm`. `App.tsx`: polling dashboard berstatus `menyusun` ikut memperbarui daftar `dashboards`, jadi judul kartu Workspace berganti tanpa muat ulang. Ikon pada chip bentuk chart belum dikerjakan. Berkas ber-CRLF: skrip sunting harus menormalkan akhir baris dulu.

### Perbaikan E2E Kotak Inbox (2026-11-11)
`PermintaanDataPage.tsx`: target sentuh di bawah `sm` minimal 44 px (`min-h-11`, tombol ikon juga `min-w-11`) untuk tombol kembali, tutup detail, chip saringan, semua tombol aksi, dan Segarkan (kini ber-aria-label). Kotak pesan punya nada lewat `kabari(teks, nada)`: sukses hijau, Perlu Data jingga berikon peringatan, Ditolak dan Permintaan dihapus netral berikon info. `KatalogDataPanel.tsx`: "Muat ulang" kini berbentuk tombol (padding, border, warna brand).

### Aturan tanpa ruang kosong dicabut (2026-11-11)
Kanvas tidak lagi melebarkan kartu sampai deretnya penuh 12 kolom (`lebarPenuhDeret` dihapus). Lebar kartu mengikuti ukuran yang diatur pengguna, jadi ruang kosong boleh ada. Detail: [[Serah Terima ke Claude Code]].

### Resize tinggi widget (2026-11-11)
Kartu non-KPI di kanvas punya pegangan tepi bawah (`data-resize="bawah"`, `cursor-ns-resize`) untuk mengubah `grid.h` 2 sampai 10 satuan baris, dengan pratinjau langsung (`previewH` ikut `susunTinggiGrid`). `onResizeWidget(id, w, h?)` menyimpan `h` di `App.tsx` dan `ShareView.tsx`. Pegangan hanya ada di mode satu halaman (layar >= 1024 px). Tinggi satu deret mengikuti kartu tertinggi, dan karena satu layar, deret lain ikut menyesuaikan.

### Legenda grafik multi-seri (2026-11-11)
`WidgetChart.tsx`: legenda bawaan (`bar-tegak`, `bar-tegak-sorot`, `bar-tegak-target`) dulu selalu mendaftar kategori sumbu X, sehingga grafik bermulti-seri seperti "Pendapatan · Target s.d. bulan berjalan" menampilkan nama bulan, bukan nama pos. Kini multi-seri memakai nama dan warna seri (`warnaSeriOpsi`), satu seri tetap per kategori.

### Ukuran widget langsung tersimpan (2026-11-11)
Permintaan pemilik: ubah ukuran widget langsung tersimpan dan langsung tampil di mode presentasi. `App.tsx`: `halamanDashboard` kini `tulisProyeksi(activeDashboard)` (dulu `d.halaman` mentah, halaman aktif basi di presentasi). `ubahTataLetak` (kartu desain template) langsung PATCH `tataLetak` + `halaman`, tidak lagi menunggu tombol Simpan, kecuali masih ada draft widget/gaya. Ini membalik catatan lama "tata letak template = draft".

### Rekomendasi AI: waktu nyata dan Mendalam 4-8 menit (2026-11-11)
`MODE_REKO` (`rekomendasiAi.ts`) kini punya `batasDetik`, `tambahanMin/Maks`, `ragamMin`. Mendalam: 4 putaran, 6 kartu, maksVarian 160, anggaran 480 dtk, "4–8 menit". Ultra: 5 putaran, anggaran 720 dtk. Server menghentikan putaran lanjutan bila `bolehPutaranLagi(lewat, rataPutaran, batas)` salah, dan timeout putaran dibatasi sisa anggaran. Durasi nyata tiap penyusunan sukses disimpan di `systemConfig.durasiReko` (10 terakhir per mode). `GET /api/rekomendasi/durasi` mengembalikan `perkiraanNyata` per mode, dan pilihan mode di Pilih Data menampilkannya ("5–7 menit (nyata, 3x)"), bila belum ada catatan memakai perkiraan bawaan. Waktu tidak pernah ditunda buatan: kalau data habis lebih cepat, penyusunan selesai lebih cepat.

### Konsistensi tema terang dan gelap (2026-11-11)
Aturan: jangan menulis `text-white` atau palet Tailwind (`red-600`, `emerald-*`, `rose-*`) atau hex di komponen aplikasi. Pakai token: `text-on-brand/on-neg/on-pos` di atas latar solid, `text-neg/pos/warn` untuk status, `hover:bg-on-brand/15` untuk hover di atas latar brand. Alasan: `on-brand` gelap di mode terang tetapi putih di mode gelap, dan `neg` di mode gelap terang, jadi teks putih manual kontrasnya rusak di salah satu mode. Diperbaiki di PermintaanDataPage, AkunMenu, GantiPasswordWajib, HalamanTabs, PanelAiMenyusun, Admin, PilihDataPage. Pengecualian sah: Login (punya varian dark), replika template `referensi/`, lapisan modal `bg-black/50`.

### Kursor AI live saat Rekomendasi AI menyusun (2026-11-11)
Waktu di panel AI kini ditulis "4 menit 39 detik" (di bawah 1 menit tetap detik). `tulisHalaman` di `server.ts` menaruh kartu satu per satu (jeda 500 ms), menjadikan halaman yang sedang disusun sebagai `halamanAktifId` sehingga tampilan pengguna ikut pindah, dan menulis `ai.kartuAktif`. Komponen `KursorAi.tsx` (fixed, tanpa klik) mengejar `[data-widget-id=kartuAktif]` dengan transisi dan label pesan AI. Poll kanvas saat menyusun 700 ms. Setelah selesai dashboard kembali ke halaman 1. Konsekuensi: tiap kartu menambah sekitar 0,5 detik ke total waktu penyusunan.

### Ultra 8-12 menit, Mendalam 4-8 menit sungguhan (2026-11-11)
`MODE_REKO.minDetik` (mendalam 240, ultra 480). `masihPutaran` menambah sampai 4 putaran di atas target selama waktu minimal belum tercapai, `bolehBerhenti` mencegah putaran kembar atau gagal menghentikan proses sebelum waktu minimal. Batas atas tetap `batasDetik`. Katalog yang habis tetap menghentikan proses, jadi data sedikit bisa tetap di bawah 8 menit. Riwayat `durasiReko` tersimpan di MySQL tabel `baris` (coll `systemConfig`, id `utama`), bukan hanya `data/db.json`: mengubahnya hanya di db.json akan ditimpa saat server start. Riwayat ultra lama [479, 330] dihapus karena dicatat dengan perilaku lama.

### Aturan minimal 3 chart dihapus (2026-11-11)
Permintaan pemilik aplikasi: jumlah chart dashboard bebas. `MIN_CHART_DASHBOARD`, field `kurang`, `saranTerkait`, tombol "Tambahkan N chart terkait" di Pilih Data, dan pelengkap otomatis sampai 3 chart di Rekomendasi AI dibuang. Yang tersisa di `cekAturanDashboard`: minimal 1 chart (dashboard tidak kosong) dan aturan semua chart berhubungan. Jangan memasang kembali batas minimal jumlah chart tanpa permintaan.

### 2026-11-11 Chart deck Marketing & Sales Management Meeting
- `src/services/templates/templateMarketing.ts`: tiap halaman diisi 2 sampai 3 chart baru, pas 7 baris (KPI h3 + chart h4), lebar per baris maksimal 12 (dulu 7 + 7 meluber di halaman 5, 6, 8, 10, dan 6 KPI w4 di halaman 2 dan 12 jadi dua baris).
- Jenis baru: area-gradasi, donat-tipis, garis-tren, gauge-target, air-terjun, bar-kapsul, scatter-gelembung, sankey-alur, bar-tumpuk, peta-panas, cincin-progres, kotak-sebaran, area-banding, treemap-porsi, bar-tegak-sorot, titik-bersumbu, jadwal-gantt, bar-mendatar-target, bar-tegak-target, corong-pipeline, gauge-kesehatan. Tidak ada jenis sama di dua halaman berdampingan.
- Angka dikunci: revenue bulanan = 186,4, per kuartal 40,4 / 46,6 / 47,4 / 52,0, biaya kuartal = 125,6, prospek 2.642 ke menang 486 (negosiasi diubah 486 jadi 612), pipeline 42,8 = korporat 16,0 + UKM 13,0 + ritel 9,0 + pemerintah 4,8, leads event per kuartal = 1.142, target 2027 per segmen = 212,4.
- Plan: `.hermes/plans/2026-11-11_chart-deck-marketing.md`.

### Asisten chat tidak menerima konteks kanvas (2026-11-11)
`server.ts:3282-3291` mengirim `prompt` apa adanya ke `ragClient.query` bersama persona, riwayat, dan KB instansi; data halaman, kartu, dan angka dashboard tidak pernah ikut. Akibat terukur: pertanyaan soal kartu/halaman dijawab "tidak ditemukan" atau dipetakan ke nama lembar Excel. Uji 53 percobaan (skrip `uji-chat.py`, `uji-chat-ulang.py`, `uji-chat-jebakan.py`): 31 `rag_error`, 5 balasan kosong, 17 berjawab (32%), median 22,7 dtk, maks 120 dtk; batas klien RAG 90 dtk (`server.ts:763`) dan galat generik di `server.ts:3381`. Bertanya beruntun = gagal beruntun (2,2 dtk); jeda 25–30 dtk membuat sebagian besar berhasil. Pengaman anti-ngawur bekerja: premis palsu dibantah, pertanyaan luar dokumen ditolak, permintaan aksi tidak diklaim; angka `Rp31.590.429.300` cocok persis dengan lembar `Saldo Piutang 2026`. Temuan kode lain: `src/services/chat/dokumen.ts:12` pola inventaris terlalu longgar ("rata-rata … per dokumen" dibajak jadi daftar dokumen), jalur QA tanpa ulang-coba, balasan kosong tidak ditulis balik sebagai galat, sitasi tidak ditampilkan (`server.ts:3309`), angka tidak lewat `angkaRingkas`. Bukti mentah: `uji-chat.jsonl` 29, `uji-chat-ulang.jsonl` 16, `uji-chat-jebakan.jsonl` 5 di `%LOCALAPPDATA%\hermes\cache\scratch\`. Perbaikan belum dikerjakan.

### Angka kanvas separuh dokumen (2026-11-11)
KPI Total Saldo 15,8 M sementara lembar `Saldo Piutang 2026` berisi 31.590.429.300; tiga bucket aging juga tepat separuh. Verifikasi angka kanvas terhadap dokumen sumber harus didahulukan sebelum menyalahkan chat.

### Produksi: butir ada di tabel, tidak keluar lewat API (2026-11-11)
Tenant `tenant-1794190499651` (YPT) di MySQL: `analisis_dokumen` 49 baris, `butir_data` 546, `usulan_halaman` 0, `chats` 1. Lewat API: `GET /api/butir-data?status=disetujui` → `{"butir":[],"total":0}`, `GET /api/analisis` → `[]`, `GET /api/berkas` → 9. Karena itu Pilih Data kosong setelah deploy walau dokumen sudah terbaca. Belum diperbaiki per 21:00.

### Deck SDM & Kinerja, ikon, dan skala gauge (2026-11-11)
`templateSdmKepegawaian.ts` (deck "SDM & Kepegawaian", kategori `sdm`, 15 halaman, 24 grafik) dan `templateKinerjaTarget.ts` (deck "Kinerja & Target", kategori `kinerja`, 15 halaman) didaftarkan di `dashboardTemplates.ts`; `tests/templateGaya.test.ts` 18 → 19. `ikonWidget.ts` +20 nama ikon (42 nama dipakai, 22 ada di peta). `WidgetRenderer.tsx` mengirim `chart.max` sebagai `max` di data chart — tanpa itu gauge 4,3/5 digambar 4,3% busur, sekarang 86% dan target 4,5 terbaca. `tsc` bersih, 570 tes lulus, commit `befed16`, live `C_g0Gbjr`; tenant YPT dan akun `admin@gmail.com`/`pengguna@gmail.com` dimigrasikan ke produksi.

## Rekomendasi AI: arahan tambahan opsional (2026-11-16)

Permintaan pemilik: "untuk yang rekomendasi ai bisa memberikan prompt selain memilih opsi buatnya, dan prompt ini sifatnya opsional saja". Plan: `C:\Salman\AI Agent\.hermes\plans\2026-11-16_rekomendasi-ai-arahan-opsional.md`.

Modal mode Rekomendasi AI kini punya kotak **"Arahan tambahan (opsional)"** di atas daftar Cepat/Seimbang/Mendalam/Ultra. Kalau diisi, kalimat itu dikirim sebagai `prompt` dan dipakai model sebagai "Permintaan pengguna"; kalau kosong, perilakunya sama persis seperti sebelumnya.

- `PilihDataPage.tsx`: state `arahan` (maks 300 karakter, penghitung `n/300`, disimpan di `localStorage` `reko-arahan-v1`), `textarea` `data-testid="rekomendasi-arahan"`, dan `prompt` hanya ikut dikirim bila terisi. Kartu mode tetap pemicu mulai, jadi arahan ditulis dulu lalu salah satu mode diklik.
- `server.ts` (`POST /api/dashboards/rekomendasi`): `permintaan` diratakan spasinya, dipotong 300 karakter (katalog sudah memakai sampai 4600 dari batas keras 8000 milik `/extract`), dan disimpan di `dashboard.ai.permintaan` — field baru di `src/types/index.ts`.
- `rekomendasiAi.ts`: `arahanRapi()` menormalkan kutip ganda dan baris baru supaya `Permintaan pengguna: "…"` tidak memutus skema JSON. Nilai yang sama otomatis dipakai di putaran lanjutan.
- `PanelAiMenyusun.tsx` menampilkan baris "Arahan Anda: …" (`data-testid="panel-ai-arahan"`) selama AI bekerja.
- Tes: `tests/rekomendasiAi.test.ts` +1 (kalimat bawaan saat kosong, kutip dirapikan, potong 300 karakter). `tsc --noEmit` bersih, `npm test` **579 lulus / 0 gagal**, bundel `index-D89LhFpx.js` (sebelumnya `CyITyKeY`).

Belum di-commit. Catatan kerja sesi ini: build wajib diulang setelah mengubah `.tsx` (`npm run build`), lalu server dijalankan ulang (`npx tsx server.ts`).

## Insight AI per halaman dashboard (2026-11-16)

Permintaan pemilik: "fitur insight ai untuk setiap halaman dashboard, jadi kaya dari dashboard ini ai langsung membaca ini lebih baik bla bla bla". Plan: `C:\Salman\AI Agent\.hermes\plans\2026-11-16_insight-ai-per-halaman.md`.

Bentuknya: strip **"Insight AI halaman ini"** di atas kanvas. Isinya satu paragraf tafsir, 2-3 **Temuan**, dan 2-3 **Saran** yang ditulis model dari angka yang SUDAH tampil di kartu halaman itu. Dibuat otomatis sekali saat halaman pertama kali dibuka, lalu disimpan; ada tombol Perbarui dan tombol sembunyikan.

Keputusan pemilik: strip di atas kanvas (bisa ditutup), dibuat otomatis sekali lalu disimpan.

- `src/services/analisis/insightHalaman.ts` (baru, murni tanpa jaringan): `sidikHalaman` (hash isi halaman), `ringkasHalamanInsight` (konteks untuk model, **batas 4500 karakter**; seri diringkas jadi jumlah titik + awal/akhir/min/maks + arah, bukan seluruh titik), `perluBuatInsight`, `insightUsang`, `rapikanJawabanInsight` (tahan ```json, penanda daftar dibuang, maks 3 butir, 400/180 karakter).
- `src/services/rag/http.ts` + `types.ts`: `insightHalaman(konteks, sector, instansi, kbId)` lewat `ambilPayloadExtract` dengan skema `{ringkasan, temuan[], saran[]}`. Prompt melarang menghitung/mengarang angka, dokumen, atau tanggal baru. Pembatas RAG (`denganIzinRag`) sudah ikut otomatis karena dipanggil di dalam `ambilPayloadExtract`.
- `POST /api/dashboards/:id/halaman/:halamanId/insight` (penulis saja): tanpa `{segarkan:true}` dan sidik masih sama → balas cache (`dariCache: true`). Provider Mock → **503** dengan pesan jujur, model gagal → 502. Tidak ada narasi cadangan: insight yang mengaku AI harus benar dari model.
- `src/components/InsightHalaman.tsx` (baru) dipasang di `App.tsx` di atas `DashboardCanvas` (kanvas widget saja, bukan deck replika, dan tidak saat status `menyusun`). Otomatis sekali per halaman per sesi lewat `Set` `sudahDiminta` (kunci `dashboardId|halamanId`). Hasil ditulis hanya ke state halaman itu, jadi draf tata letak yang belum disimpan tidak tertimpa.
- Lencana **"halaman berubah"** muncul bila sidik insight beda dari isi halaman sekarang; pengguna lalu menekan Perbarui.
- Peran `pengguna` (bukan penyusun) hanya melihat insight yang sudah tersimpan; tanpa insight, strip tidak ditampilkan.
- Tes: `tests/insightHalaman.test.ts` (4 tes: sidik stabil/berubah, usang vs belum ada, konteks terpotong 4500 + arah tren, jawaban berpagat markdown dirapikan & hasil kosong ditolak). `tsc --noEmit` bersih, `npm test` **583 lulus / 0 gagal**, bundel `index-C_WPYBnD.js`. Rute diuji tanpa sesi → **401** (terdaftar, bukan 404).
- Batas yang diakui: insight dihitung dari widget yang TERSIMPAN di halaman, bukan dari hasil penyaringan filter dashboard; mode presentasi, tautan bagikan, dan deck replika belum memasang strip ini.

### Penyesuaian: chip satu baris dengan periode & kategori (2026-11-16)

Permintaan pemilik: "jadikan satu baris dengan periode dan kategori". Strip blok di atas kanvas diganti **chip satu baris** yang duduk sebaris dengan chip filter Periode / Unit Kerja / Kategori:

- Chip: ikon + "Insight AI" + cuplikan kalimat pertama (`max-w-[24rem]`, terpotong elipsis), lencana "berubah" bila usang, spinner saat bekerja. Diklik membuka panel melayang (`absolute right-0 top-full`, `z-50`, lebar `min(26rem, 100vw-2rem)`) berisi ringkasan, Temuan, Saran, tombol Perbarui, dan waktu dibuat. Klik di luar atau Escape menutup.
- `GlobalFiltersBar.tsx` menerima prop `sisipan` di ujung kanan baris (`ml-auto`, pindah ke kiri tombol Simpan/Reset bila tata letak sedang berubah). Bar juga TIDAK lagi mengembalikan `null` bila dashboard tidak punya dimensi filter tetapi ada `sisipan`.
- `App.tsx`: satu tempat pemasangan (di `sisipan`), bukan blok terpisah di atas kanvas. Tetap dilewati saat status `menyusun` dan pada deck replika.
- Bukti: `tsc` bersih, tes insight 4/4, build `index-BHeJe1Ht.js`, server hidup (`/api/versi` → `BHeJe1Ht`).

## Filter Periode tidak mengubah apa pun — sebab dan perbaikan (2026-11-16)

Keluhan pemilik: "pindah-pindahin periodenya tidak ada yang berubah di halamannya". Diukur lewat API pada dashboard nyata (akun `admin@gmail.com`, `/api/dashboards` lalu `/api/dashboards/:id`), bukan ditebak:

- Dari **81 kartu** di `dash-1794412808169`, hanya **4 kartu** punya `periodeData` bulanan (Jan–Sep 2026). Sisa 77 kartu **tidak punya dimensi waktu sama sekali** (`periode` kosong, tanpa `periodeData`).
- Pilihan dropdown periode dulu dibangun HANYA dari kolom `periode`, sehingga isinya `2026`, `Okt 2026`, `2027`, `Jan`, `Feb` — bukan Januari–September yang sebenarnya tersimpan di `periodeData`.
- `cocokFilter` menganggap kartu tanpa `periode` selalu cocok. Jadi memilih periode menyembunyikan paling banyak satu-dua kartu, dan **tidak pernah mengganti angka** di kartu mana pun. Karena itu terasa "tidak ada yang berubah".

Perbaikan:

- `src/services/filter/periode.ts` (baru, murni): `periodeTersedia` (kolom `periode` + semua `periodeData[].periode`, urut kronologis dengan `urutPeriode`), dan `cocokPeriode` dengan aturan: kartu tanpa dimensi waktu tetap tampil (kalau disembunyikan, papan kosong), kartu ber-`periodeData` cocok bila memuat periode itu, kartu satu periode cocok bila tahun dan bulannya sejalan ("2026" tetap tampil saat memilih "Mei 2026" dan sebaliknya).
- **Pilihan periode kini BENAR-BENAR mengubah isi kartu**: `periodePilihan` diteruskan `App.tsx` → `DashboardCanvas` → `WidgetCard`; kartu yang punya `periodeData` langsung pindah ke periode itu (efek baru ditaruh SETELAH efek reset periode supaya menang). Berlaku juga di `ShareView`.
- `GlobalFiltersBar`: pilihan periode dari `periodeTersedia`, plus keterangan **"x dari y kartu"** saat ada filter aktif (`data-testid="filter-jumlah"`) — umpan balik ini perlu karena banyak kartu memang tidak bisa tersaring.
- Tes: `tests/filterPeriode.test.ts` (5 tes: pilihan dari periodeData, urutan kronologis, kartu tanpa waktu tetap tampil, kartu bulanan cocok/tidak, tahun vs bulan). `tsc` bersih, `npm test` **588 lulus / 0 gagal**, bundel `index-B87-WiLt.js`.

Batas yang jujur: kartu yang datanya tidak punya dimensi waktu tetap tidak berubah saat periode diganti — itu memang sifat datanya, bukan bug filter. Yang berubah sekarang: pilihan periodenya benar (Jan–Sep 2026), kartu ber-periodeData berganti isi, dan jumlah kartu tampil disebut.

### Grafik ikut memotong sumbu ("s.d. Mei 2026") — 2026-11-16

Klarifikasi pemilik: "harusnya chartnya juga berubah sesuai periode yang dipilih". Keputusan yang dipilihnya: **potong sumbu sampai periode terpilih** (Jan–Mei 2026), bukan satu titik dan bukan sekadar sorotan.

- `potongSumbuPeriode(xAxis, pilihan)` + `terapkanPeriode(widget, pilihan)` di `src/services/filter/periode.ts`: sumbu-x yang seluruhnya berisi periode (bulan/tahun) dipotong inklusif sampai periode terpilih, dan data tiap seri dipotong sepanjang sumbu baru.
- Aman: sumbu berisi nama akun/wilayah tidak pernah dipotong; kalau tidak ada titik sebelum periode pilihan, grafik dibiarkan utuh (jangan mengosongkan kartu). Pilihan setahun ("2026") = sampai Desember 2026, jadi tidak memotong sumbu yang berakhir September.
- Kartu ber-`periodeData` tidak dipotong di sini — kartu itu tetap diganti isinya oleh `WidgetCard` lewat pemilih periode kartu.
- Diterapkan di dua tempat: `widgetsTampilInternal` (`App.tsx`, sekaligus memberi efek ke deck replika lewat `nilaiReplika`) dan `widgetsTampil` (`ShareView.tsx`).
- Tes `tests/filterPeriode.test.ts` 5 → 9: potong Jan–Mei, tanpa filter utuh, pilih setahun utuh, periode sebelum data → utuh, sumbu bulan tanpa tahun, sumbu akun tidak dipotong, dan pemotongan data seri.
- Bukti: `tsc` bersih, `npm test` **592 lulus / 0 gagal**, bundel `index-BW4DbDGm.js`.

Belum di-commit.

### Navigasi strip halaman untuk 17 halaman (2026-11-16)

Keluhan pemilik: strip halaman sulit digeser sehingga halaman di luar layar tidak terlihat. Strip memang menyembunyikan scrollbar (`no-scrollbar`), dan dashboard ini punya 17 halaman (Ringkasan, Realisasi, Kumulatif, Anggaran, Pendapatan, Tagihan, Bulanan, Serapan, Piutang, Administrasi, Penagihan, Proyek Tel-U, Portofolio, Laba, Kinerja Unit, Dokumen, Volume Waktu).

Perubahan `src/components/HalamanTabs.tsx`:

- Tombol panah kiri/kanan di kiri-kanan strip, hanya muncul bila masih ada sisa gulir (toleransi 4 px), menggeser 70% lebar strip.
- Roda mouse vertikal di atas strip jadi gulir horizontal (listener native `passive: false`, jadi halaman tidak ikut tergulir).
- Tab aktif otomatis `scrollIntoView` setiap halaman berganti; `ResizeObserver` memperbarui status panah saat lebar berubah.
- `data-testid` baru untuk uji: `strip-halaman-gulir`, `halaman-kiri`, `halaman-kanan`.

Bukti: `tsc` bersih, build sukses, server hidup dengan bundel `index-DYeerfwE.js` (`/api/versi` → `DYeerfwE`). `npm test` tidak dijalankan ulang untuk perubahan ini karena hanya komponen UI (tes terakhir 592 lulus).

