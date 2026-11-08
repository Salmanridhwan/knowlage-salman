# Verifikasi Perbaikan — HEAD `8b186f7` (3 Nov 2026, ronde 5)

**Peran:** tester. Tidak satu baris kode produksi pun saya ubah. Semua angka di bawah berasal dari
`data/db.json`, log server `data/.uji-server4.log`, pengukuran DOM, dan 3 analisis screenshot.

## 1. Meta ronde

| Item | Nilai |
|---|---|
| Rentang commit | `89f19c3` → **`8b186f7`** = **8 commit**, 26 file, **+1074 / −129** |
| Commit | `298bc42` grafik sapuan tidak habis untuk KPI + prompt umum pakai segmen bawaan · `e0a99f6` kartu KPI/tabel/narasi digambar wajah Template Chart · `1908e3f` bingkai & grafik sama persis dengan Template Chart di setiap gaya · `4f1f152` versi bundel dibaca ulang tiap `/api/versi` · `d3f268e` Warna Grafik dari Gaya Semua berlaku lagi di grafik katalog · `90e14f5` satu Template Dashboard untuk setiap gaya Template Chart · `40b5d22` grafik ber-`chartId` benar-benar digambar renderer Template Chart · `8b186f7` klik KPI/grafik menyingkap sumber dokumennya |
| Unit test | **313 lulus / 0 gagal** (ronde lalu 303, +10) |
| Typecheck | `npx tsc --noEmit` **bersih** |
| Build | sukses, bundel UI baru **`index-CIOI2b-Z.js`** (ronde lalu `index-BnW6Gq7_.js`) → **redeploy wajib**, produksi masih `e583358` |
| Harness fungsi | `8 lulus / 2 gagal` — 2 kegagalan = utang lama (lihat §5) |

## 2. Verdict tiga kriteria Anda

| Kriteria | Verdict ronde ini | Bukti |
|---|---|---|
| **R-1** tiap halaman > 5 widget | **LULUS (dengan catatan)** — plafon lama 4/widget/halaman sudah tidak menahan; halaman bisa 6, 7, bahkan 9 widget | run nyata: 3 halaman = 7/6/7; run lain: 5 halaman = 5/9/7/6/2 |
| **R-2** chart diambil dari Template Chart, tidak membuat baru | **LULUS untuk jalur asisten** (5/5 dan 13/13 chart punya `chartId` katalog) — **BELUM untuk jalur Template Dashboard** (0 dari 5 chart) | `data/db.json` + menu ⋮ "Ganti Template Chart & Judul" |
| **R-3** kanvas bisa ganti gaya semua / beberapa | **LULUS** — 29/29 widget di 5 halaman ikut berganti `blok`, tersimpan ke server; seleksi sebagian sudah terbukti ronde lalu (3 kartu lintas halaman) | UI klik → PATCH `200` (`req=ed316dda`) → `db.json` |

**Tambahan yang berubah wajah (dan perlu Anda lihat sendiri):** kartu KPI/tabel/narasi di kanvas kini
digambar oleh renderer katalog yang sama dengan halaman Template Chart — di DOM terlihat **87 SVG / 0
canvas** untuk 7 kartu non-grafik, dan **panel "SUMBER DATA"** menampilkan PDF + halaman + keyakinan +
kutipan saat kartu diklik (`Laporan-Tahunan-PAM-JAYA-2024.pdf`, Hal. 6, keyakinan 95%).

## 3. Run chat end-to-end (bukti utama, bukan simulasi)

Server lokal `8b186f7`, tenant PDAM, dokumen 9 PDF. Run memakai `curl` SSE tanpa pemotong waktu.

| | Run A — prompt bernomor 3 halaman | Run B — prompt umum ("Buat dashboard untuk kinerja PDAM secara umum") |
|---|---|---|
| Hasil | `dash-1793698827682` | `dash-1793699759367` |
| Selesai | **8 m 20 dtk** (`latencyMs 499897`) | **4 m 57 dtk** (`latencyMs 297262`) |
| Halaman | 3 | 5 (segmentasi bawaan — klaim `298bc42` TERBUKTI) |
| Widget | **20** | **29** |
| Isi per halaman | 7 / 6 / 7 → **3/3 di atas 5** | 5 / 9 / 7 / 6 / 2 → **3/5 di atas 5** |
| Grafik | 5 | **13** |
| Grafik dengan `chartId` | **5/5 = 100%** | **13/13 = 100%** |
| `chartId` unik terpakai | 4 | **8** (`kpi-kartu, garis-tren, bar-tegak, bar-mendatar-peringkat, combo-batang-garis, donat-tebal, tabel-ringkas, narasi-insight`) |
| `rancangan` tersisa | 0 | 0 |
| Transparansi | jujur: 4 area gagal dibaca | jujur: 5 butir `tidakAda` **+** daftar "Halaman yang isinya kurang dari 6 widget karena dokumen tidak memuat indikator lain: Ringkasan (5), Wilayah (2)" |
| RAG | 17 `/extract`, 10 gagal (429) | 21 `/extract`, 14 gagal (429) |

**Perbandingan dengan ronde `89f19c3`:** dulu run 2–3 halaman **tidak pernah selesai** (116–167 `/extract`
gagal, >26 menit, 6 widget/0 grafik). Sekarang dua run **selesai** dengan 20 dan 29 widget serta 5 dan 13
grafik. Perbaikan kuota KPI-vs-grafik (`298bc42`) + segmentasi bawaan adalah penyebab utamanya.
Kendala yang tersisa murni throughput layanan `/extract` (429), bukan lagi logika penyusun.

**Grafik "banyak" vs "cepat":** Run B = 13 grafik dalam 5 menit — sesuai preferensi Anda.

## 4. TEMUAN BARU (P1) — isi kartu kanvas terpotong; label sumbu X hilang

Ini **cacat visual serius** yang muncul karena renderer katalog baru bertemu layout kanvas lama.

### Bukti pengukuran DOM (dashboard `dash-1793699759367`, halaman Keuangan, 9 kartu)

| id widget | tipe | `grid.h` di DB | tinggi kartu di DOM | tinggi canvas ECharts |
|---|---|---|---|---|
| sw-kpi-5 | kpi | 2 | 70 px | — |
| hd-2-3 | kpi | 2 | 70 px | — |
| hd-2-4 | kpi | 2 | 70 px | — |
| w-grafik-2 | combo | **4** | **70 px** | **100 px** |
| hd-2-7 | line | **4** | **70 px** | **100 px** |
| w-grafik-3 | donut | **4** | **70 px** | **100 px** |
| w-grafik-4 | hbar | **4** | **70 px** | **100 px** |
| w-tabel-1 | table | **4** | 70 px | — |
| sw-investasi-6 | narasi | **4** | 70 px | — |

- `grid.h=2` dan `grid.h=4` menghasilkan tinggi yang **sama persis (70 px)** → tinggi kartu tidak
  menghormati `grid.h`.
- Canvas 100 px di dalam kartu 70 px dengan `overflow-y: hidden` → **±30–67 px bagian bawah terpotong**.
- Container kanvas: `canvas-tegas … overflow-hidden` (tinggi total 330 px) — `DashboardCanvas.tsx`
  **tidak berubah** di ronde ini (`git diff 89f19c3..HEAD` kosong), jadi clamp "muat satu layar" sudah ada
  sebelumnya dan kini menelan isi katalog yang lebih tinggi (`min-h-[120px]` di `KartuKatalogGrafik`,
  `min-h-[190px]` di `ChartEcharts` non-padat, plus strip SUMBER DATA di dalam kartu).

### Bukti visual (3 analisis screenshot terpisah, gaya default & `blok`)

- **Label sumbu X tidak pernah tampil** di semua grafik kanvas (line, combo, donut, hbar). Label Y tampil
  normal. Jadi "sumbu waktu/wilayah" tidak bisa dibaca sama sekali.
- Angka besar KPI **terpotong di dasar kartu** (`3.181.7…`, `941.9…`, `571.403.990`).
- Donut "Komposisi Pegawai 2024" terpotong di bawah; legenda "279…" ter-clip.
- Judul kartu tabel terpotong di tengah kata **tanpa elipsis** ("Sebaran Pelanggan, Air Terjual, NRW, dan Pengaduan per…"); header kolom "Wilayah layan" terpotong.
- Palet gaya **berhasil**: `blok` memberi warna seri tegas (magenta/kuning/oranye/hijau) → klaim `d3f268e`
  ("Warna Grafik dari Gaya Semua berlaku lagi di grafik katalog") **TERBUKTI**.

### Kontrol pembeda (penting untuk Anda)

Halaman **Template Chart** (renderer yang sama) **menampilkan label sumbu X dengan benar**: "Jan, Feb, Mar …
Des" dan "6 Okt, 12 Okt, 18 Okt, 24 Okt, 30 Okt". Jadi ini **bukan** bug `ChartEcharts`/katalog, melainkan
**ruang tinggi kartu di kanvas** (mode "satu halaman" memotong tinggi baris) + `xAxis` berisi nama bulan
panjang ("Januari"…×12) yang butuh ruang lebih.

### Usulan perbaikan (untuk developer, saya tidak menyentuh kode)

1. Pada kanvas multi-halaman, tinggikan baris minimum untuk kartu katalog (`BARIS_MIN`/`tataTinggiKanvas`)
   atau hormati `widget.grid.h` (h=4 harus > h=2), dan jangan biarkan `overflow-y: hidden` memotong canvas.
2. Atau teruskan `padat` ke `KartuKatalogGrafik` saat ruang sempit, dan set `grid.bottom` ECharts secukupnya
   + `axisLabel.interval`/`hideOverlap` agar label tetap masuk.
3. Ringkas label kategori untuk ruang sempit ("Januari" → "Jan") dan/atau rotasi label.
4. Pindahkan strip "SUMBER DATA" keluar dari badan kartu tetap-tinggi (mis. hanya saat kartu terpilih),
   karena ia memakan ruang yang dipakai angka KPI.

## 5. Temuan carry-over (masih terbuka di `8b186f7`)

| Kode | Temuan | Status & bukti |
|---|---|---|
| **P1** | **Jalur Template Dashboard tidak menulis `chartId`** | `tpl-ringkasan` → `dash-1793698490748`: 12 widget, **5 chart, 0 `chartId`**. Template gaya baru (`90e14f5`) menyalin widget dari `TEMPLATE_RINGKASAN` (`dashboardTemplates.ts:215`) yang tidak punya `chartId`, hanya `varianStyle`. |
| P2 | N-01: periode berbeda dibuang ganda | harness: `[Tren produksi air per bulan, per tahun]` → **1 terpasang, 1 `dilewati`**. `KATA_UMUM` masih membuang `bulan/tahun/tren/jumlah/…` dan gerbang `bagiHalamanDiminta` masih memakai `widgetKembar` (`susunHalaman.ts:257`) |
| P2 | N-03: elipsis di field selain `title`/`periode` | Run A/B: 3–5 tempat berelipsis, semuanya di **`subtitle`** dan `dashboard.description`; `tanpaElipsis` memang hanya dipasang untuk `title`/`periode` |
| P2 | `rancangan` tidak dibuang saat ganti Template Chart dari menu | harness: `pakaiChartKatalog(...)` → `chartId=bar-mendatar-peringkat` ✅ tapi `rancangan={"tipe":"line"}` masih ada |
| P3 | `gaya.chart[id] = 'default'` ditulis walau palet tidak dipilih | `gayaSemua.ts:33` `palet || 'default'` |
| P3 | `pilihChart` rapuh pada `chart.xAxis` bertipe string | hanya terjadi pada fixture QA (data nyata 23/23 array) — guard murah, semua widget kini lewat `pilihChart` |
| Info | Template gaya perlu pemanasan data | `tpl-gaya-koran` → `409` "Data template masih disiapkan… progres 0/10"; `tpl-gaya-default` → status "belum". Angka dalam template bersifat **ilustratif** (komentar sumber: "Seluruh angka ilustrasi") |

## 6. Catatan UX yang saya temukan saat menguji (bukan bug fungsi)

- Modal baru bernama **"Gaya Widget"** (header: *"29 kartu · perubahan langsung terlihat"*) punya sakelar
  **"Semua kartu" / "Pilih beberapa"**, tile desain `desain-{default,ringkasan,analitik,trafik,kaca,tirta,aurora,neon,blok,bento,koran}`, **dua baris palet** (warna kartu: Bawaan/Biru Muda/…/Gelap; warna grafik: Bawaan/Biru (Brand)/…/Monokrom), dan tombol **"`Ikut tema`"** (`data-testid="desain-ikut"`).
- **Tombol "Selesai" di modal hanya menutup** (`GlobalStyleModal.tsx:176 onClick={onClose}`) — perubahan
  masih **draf**; tersimpan hanya setelah menekan **"Simpan"** di header kanvas (`handleApplyStyleToAll`
  → `setDrafGaya` → PATCH). Dalam uji saya: klik Kaca → Selesai = **0/29 tersimpan**; klik Blok → Selesai →
  Simpan = **29/29 tersimpan**. Aman secara fungsi, tapi kata "Selesai" + "perubahan langsung terlihat"
  mudah ditafsir sudah permanen. Saran: ubah label jadi "Tutup (belum tersimpan)" atau simpan otomatis.
- Navigasi antar-rute di lingkungan uji saya kadang kehilangan sesi (mendarat ke halaman Masuk) —
  artefak cara uji, bukan produk.

## 7. Kriteria terima ronde berikutnya

1. Semua kartu katalog di kanvas menampilkan **label sumbu X** (uji: dashboard hasil asisten, gaya default
   & `blok`, screenshot per halaman) dan **tidak ada** angka KPI/legenda/baris tabel yang terpotong.
2. `grid.h=4` harus menghasilkan kartu lebih tinggi dari `grid.h=2` (ukuran DOM, bukan tebakan).
3. Dashboard dari **Template Dashboard** juga menulis `chartId` katalog (target 100% chart, sama seperti
   jalur asisten).
4. `KATA_UMUM`/`widgetKembar` tidak lagi membuang butir yang bedanya hanya periode (`per bulan` vs
   `per tahun` harus dua-duanya terpasang).
5. `tanpaElipsis` mencakup `subtitle` dan `dashboard.description`.
6. Menu ⋮ → Ganti Template Chart menghapus `rancangan` kartu.
7. Run nyata dengan 429 tetap selesai (sudah tercapai) dan **`areaSapuanSibuk`** diturunkan (mis. retry
   backoff + pending-antrian) agar halaman tidak mandek di 5–2 widget.

## 8. Cara mereproduksi

```bash
git log --oneline 89f19c3..HEAD                    # 8 commit
npm test && npx tsc --noEmit && npm run build      # 313/0, bersih, index-CIOI2b-Z.js
SESSION_SECRET=$(cat data/.uji-secret) npx tsx server.ts > data/.uji-server4.log 2>&1 &
npx tsx scripts/mint-sesi.ts                       # token sesi QA lokal (userId wajib)
curl -N -X POST -H "Content-Type: application/json" -H "Cookie: aionesboard_session=$T" \
  --data @data/.uji-body4.json http://127.0.0.1:3000/api/chat
# ukuran akhir: baca data/db.json → dashboards[id].halaman[].widgets (bukan dashboard.widgets)
```

Dashboard hasil uji ronde ini (silakan hapus dari UI bila sudah tidak perlu):
`dash-1793698827682`, `dash-1793699759367`, `dash-1793698490748`. Data Anda yang lain
(Pijar `dash-1793601044649`, bank bjb, Tirta Moedal, Dashboard Baru) **tidak saya sentuh** — hanya dibaca.
