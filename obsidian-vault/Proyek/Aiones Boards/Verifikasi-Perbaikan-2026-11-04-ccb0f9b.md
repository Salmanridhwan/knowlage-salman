# Verifikasi QA — ronde `ccb0f9b` (template rapat bagian + Korporat + impor besar)

**Tanggal uji:** 4 November 2026 · **Peran:** tester (tidak mengubah satu baris kode pun)
**Repo:** `C:\Salman\PROJEK\aiones-boards` branch `main` · **HEAD teruji:** `ccb0f9b` (= `origin/main`, SHA penuh `ccb0f9b6fb171e3dfe970c706e87a823e669aad6`)
**Rentang ronde ini:** `8b186f7..ccb0f9b` = **4 commit, 29 file, +1383 / −86**

| commit | isi |
|---|---|
| `585d5b0` | Template rapat bagian: gaya Korporat, 6 chart rapat, template deck |
| `4e10fba` | Template rapat: enam deck bagian disatukan, nama ikut instansi login |
| `bee2c40` | Template Rapat Manajemen tanpa nama instansi; jumlah chart asisten ikut kalimat |
| `ccb0f9b` | Impor Excel/CSV: berkas >2 MB tidak ditolak + lebar kolom pakai `reduce` |

---

## 1. Quality gate (semua dijalankan ulang di HEAD ini)

| pemeriksaan | hasil |
|---|---|
| `npm test` | **321 lulus / 0 gagal** (ronde sebelumnya 313 → +8, termasuk `tests/templateBagian.test.ts`) |
| `npx tsc --noEmit` | bersih |
| `npm run build` | sukses → **`dist/assets/index-CWghAYz_.js`** (416.492 B, sha256 `30ddaa46d7d52dde6685654f43b423ff3d4ff7cfadba5040e06547a6362bd34b`) |

Bundel UI berubah → **redeploy wajib** bila sudah lulus uji visual. Produksi masih `e583358` (`/api/versi` = `{"versi":"Cv20Iunz"}`).

## 2. Verifikasi klaim developer — satu per satu

| klaim commit | verdict | bukti |
|---|---|---|
| Semua kartu template bagian memakai chart Template Chart (`chartId`) | **LULUS** | db nyata `dash-1793754712784`: **25/25 kartu punya `chartId`** (termasuk KPI/tabel/narasi); 10 `chartId` unik: `kpi-kartu, combo-batang-garis, daftar-progres, alur-tahap, bar-mendatar-target, donat-tebal, papan-isu, tabel-status, kpi-target, narasi-insight` |
| 6 chart rapat baru masuk katalog | **LULUS** | `templateBagian.ts` memakai `kpi-target / papan-isu / tabel-status / daftar-progres / alur-tahap / bar-mendatar-target`; lolos `npm test` |
| Gaya "Korporat" (varian ke-12) | **LULUS** | `VARIAN` = 12 varian, ending `bento, koran, korporat`; modal "Gaya Widget" menampilkan **13 tile** (`desain-ikut … desain-korporat`) |
| Jumlah chart asisten ikut kalimat | **LULUS di jalur builder, GAGAL di jalur widget** | lihat §4 N-1 |
| Berkas >2 MB tidak ditolak | **LULUS** | CSV **120.001 baris / 5,45 MB** (payload JSON 7,26 MB) → `/api/impor/pratinjau` **HTTP 200 dalam 2,89 s**, `totalBaris=120000`, 8 kolom, 6 kolom numerik terdeteksi, tanpa stack overflow |
| Deck = slide per bagian, tinggi dihormati | **LULUS untuk KPI, GAGAL untuk grafik** | lihat §4 N-2 |

## 3. Kriteria user (tiga hal yang Anda minta) pada ronde ini

### R-1 "tiap halaman di atas 5 widget"
- **Jalur asisten (builder)** — LULUS, dan kini **bisa diperintah jumlah**: `Buat dashboard dengan 3 chart kinerja keuangan PAM JAYA` → **1 halaman, 3 kartu, 3 chart, 3/3 `chartId`** (`dash-1793755903185`), run 10 menit. Kalimat kecil (`max ≤ 6`) sengaja tidak dipaksa jadi deck/berbanyak halaman — masuk akal.
- **Template baru (deck)** — **BELUM sesuai kriteria**: 5 slide berisi **6 / 5 / 5 / 2 / 7** kartu → **3 slide ≤ 5** (terutama "Isu & Action Plan" hanya 2). Format deck memang slide presentasi, jadi **perlu keputusan Anda**: apakah aturan ">5" dikecualikan untuk template deck, atau deck perlu diisi ulang.
- Run lama (`8b186f7`) tetap jadi rujukan: 3 halaman 7/6/7 dan 5 halaman/29 widget.

### R-2 "chart wajib diambil dari Template Chart"
| jalur | chartId | verdict |
|---|---|---|
| Template **baru** `tpl-bagian-rapat` | **25/25** | **LULUS** |
| Asisten builder dengan jumlah chart | **3/3** | **LULUS** |
| Asisten run penuh (`8b186f7`) | 13/13 & 5/5 | LULUS |
| **Jalur "widget dari dokumen"** (prompt tanpa kata "dashboard") | **0/1** | **GAGAL — baru** |
| Template **lama** (`tpl-ringkasan` → `dash-1793753991414`) | **0/5 chart** | **GAGAL — carry-over P2** |

### R-3 "canvas bisa ganti gaya semua / beberapa"
- **View deck baru**: LULUS dua-duanya.
  - Semua: **25/25 widget** di **5 slide** → `style.desain=korporat`, `gaya.desain=korporat` tersimpan (PATCH).
  - Subset: pilih 2 kartu **lintas slide** ("Executive Summary · Pendapatan" + "Keuangan & Biaya · Anggaran vs Realisasi") → **tepat 2/25 jadi `bento`, 23 tetap `korporat`** — tidak ada efek samping ke kartu lain.
  - Modal sudah membaca **"25 kartu"**, bukan halaman aktif saja → perbaikan dari `8b186f7` bertahan.
- **View kanvas biasa**: LULUS di ronde sebelumnya (29/29 blok), prosedur tetap **modal → Selesai (draf) → Simpan di header**; tombol "Selesai" masih bukan tombol simpan (catatan UX P3).
- Regresi level fungsi: `terapkanGayaSemua(korporat)` → **15/15** (`dash-1793632442112`) dan **29/29** (`dash-1793699759367`).

## 4. Temuan baru (urut dari yang paling mengganggu)

### N-1 (P1) Jalur "buat N chart" tanpa kata "dashboard" menghasilkan 1 kartu & tidak dari katalog
- `Buat 1 chart pendapatan usaha PAM JAYA per tahun` → `dash-1793754171285`: 1 widget `bar`, **`chartId = None`**, disimpan sebagai `widgets` datar **tanpa `halaman[]`** (`widget.halaman = None`).
- `Buat 3 chart kinerja keuangan PAM JAYA dalam satu halaman` → **tetap 1 kartu** (`dash-1793755223958`), balasan: *"…dibuat berisi **satu widget** dari data dokumen instansi…"* → jumlah **tidak** dipatuhi di jalur ini (`server.ts:2697`).
- Pembanding: prompt yang sama **dengan kata "dashboard"** masuk builder → 3/3 `chartId`. Jadi akarnya **routing niat**, bukan pemangkasan di `generate.ts` (potongan Step 3b2-nya bekerja benar).
- Efek ikutan: dashboard berbentuk datar (tanpa `halaman[]`) membuat pengukuran lintas halaman (kriteria R-1/R-2) dan navigasi halaman tidak konsisten.

### N-2 (P1) Grafik pada view deck TIDAK tergambar, padahal data lengkap
Pada slide "Keuangan & Biaya" (`dash-1793754712784`):
- **`Anggaran vs Realisasi`** (`bar-mendatar-target`): canvas 569×175 px, hanya **±428 piksel berwarna**, tidak ada batang/sumbu/label kategori yang terlihat.
- **`Komposisi Biaya`** (`donat-tebal`): canvas **131×175 px** — donut kehilangan nyaris seluruh lebar (legenda merampasnya), hampir semua piksel hitam; hanya legenda + "100 Total" yang muncul.
- Data di db **sempurna**: `xAxis=['Penggantian pipa','Penurunan NRW',…]`, `series=[Anggaran(5 nilai), Terserap(5 nilai)]` dan donut `Porsi=[39.9,28.4,16.2,10.2,5.4]`. Jadi ini **murni render/layout**, bukan data pemanasan gagal.
- Titik kode: `src/components/referensi/DashboardBagian.tsx:123` merender `<WidgetRenderer … padat>`; mode `padat` + lebar kartu yang diperebutkan legenda membuat plot runtuh. Kontrol: halaman **Template Chart** (`/#/v/templates/chart`) menampilkan grafik + label sumbu dengan benar, jadi komponen katalognya tidak salah — khusus deck yang keliru.

### N-3 (P1, carry-over tapi kini ketemu akarnya) Kanvas biasa memotong kartu & membuang label sumbu X
Diukur ulang di bundel `CWghAYz_` pada `dash-1793699759367`:
- 9 kartu `[data-widget-id]`, **semuanya 70–84 px**, `overflow-y: hidden`; **canvas grafik 120 px** di dalam kartu 80 px → ±40 px terpotong (label sumbu X & digit bawah KPI hilang).
- Akar presisi: kartu **tidak pernah diberi `gridRow`** (`el.style.gridRow = ""`) sedangkan induknya `grid-template-rows: 84px` (satu baris) + `grid-auto-rows: auto`; `grid.h` dari db (2/3/4) diabaikan. Algoritma `DashboardCanvas.tsx:187–197,404` (`BARIS_MIN = 84`, `tataTinggiKanvas`, baris KPI tunggal) memaksa muat satu layar.
- Template deck baru justru **contoh yang benar**: `gridRow: span tinggi` (`DashboardBagian.tsx:110,129`). Saran: pakai pola span yang sama di kanvas, atau jangan clamp tinggi total ke satu layar.

### N-4 (P2) Elipsis sudah ada di DALAM data template baru
`Anggaran vs Realisasi` menyimpan `xAxis` dengan nilai `'Ketepatan layanan…'`. `tanpaElipsis` tidak akan pernah membersihkan ini karena truncation terjadi saat authoring template, bukan saat render. Perbaiki datanya, bukan renderernya.

### N-5 (P2, masih terbuka dari ronde lalu) Dedupe periode kabur
Harness: dua chart "Tren produksi air **per bulan**" dan "**per tahun**" → yang tahun **dilewati** (`terpasang=1, dilewati=Tren produksi air per tahun`). `susunHalaman.ts` masih memakai gerbang `widgetKembar`.

## 5. Carry-over P2/P3 dari `8b186f7` (masih terbuka, tidak memblokir)
1. Template lama (`tpl-ringkasan`, `tpl-gaya-*`) tetap 0 `chartId`.
2. `katalogCocok.ts` tidak membuang `rancangan` saat kartu pindah ke katalog.
3. `tanpaElipsis` belum menyentuh `subtitle`/`description`.
4. `gaya.chart[id]='default'` berisiko saat palet kosong.
5. Template butuh pemanasan; angka template sebagian ilustratif — untuk deck baru pemanasannya **bersih (25/25, 0 panggilan `/extract`)** sehingga lebih murah daripada jalur asisten.
6. Catatan UX: tombol "Selesai" pada modal Gaya hanya menutup draf; penyimpanan tetap lewat "Simpan" di header.

## 6. Catatan operasional uji
- Sesi UI lokal sempat tiga kali jatuh ke halaman login; pemulihan baku: suntik cookie + `localStorage.aionesboard_user` + **`Page.reload` penuh** (rute hash `#/v/workspace/d/<id>` tidak cukup dengan `navigate`). Ini keterbatasan harness, bukan produk.
- Run chat nyata ronde ini: 42 dtk (jalur widget), 42 dtk (jalur widget kedua), **10 menit** (builder). Layanan RAG mencret halus: total **6 `extract gagal`** di log; balasan asisten tetap jujur: *"⚠️ 2 bagian dokumen gagal dibaca karena layanan dokumen sedang sibuk"*.
- Dashboard uji ronde ini (silakan Anda bersihkan sendiri): `dash-1793753991414`, `dash-1793754171285`, `dash-1793754712784` (deck, kini 2 korporat→2 bento dari uji subset), `dash-1793755223958`, `dash-1793755903185`. Data user asli (`Pijar`, bank bjb, Tirta Moedal, Dashboard Baru) tidak disentuh.

## 7. Verdict akhir & saran

| aspek | verdict |
|---|---|
| Quality gate | **LULUS** (321/0, tsc, build) |
| R-2 chart dari Template Chart | **LULUS** untuk template baru & builder; **GAGAL** untuk jalur widget-tanpa-"dashboard" dan template lama |
| R-3 gaya semua/beberapa | **LULUS** (termasuk view deck, subset lintas slide) |
| R-1 tiap halaman >5 | **LULUS** di jalur asisten; **perlu keputusan Anda** untuk deck (6/5/5/2/7) |
| Impor >2 MB | **LULUS** |
| Render grafik deck (N-2) | **GAGAL** — jangan deploy sebelum ini diperbaiki |
| Render kartu kanvas (N-3) | **GAGAL** — carry-over, akar sudah terbukti |

**Rekomendasi:** tahan redeploy sampai N-2 (grafik deck tidak tergambar) dan N-3 (kartu kanvas 70–84 px, `gridRow` tidak pernah dipasang) diperbaiki — dua-duanya mengenai wajah produk di layar pertama user. N-1 (routing "buat N chart") sebaiknya ikut, karena user akan sering memakai kalimat itu. Sisa P2/P3 boleh menyusul. Produksi saat ini tetap `e583358` dan sehat.

---

## 8. Perubahan kriteria terima & verdict ulang (keputusan user, 4 Nov)

Dua keputusan user setelah laporan ini:

1. **Redeploy DITAHAN** sampai **N-2** dan **N-3** diperbaiki.
2. **Kriteria R-1 diganti.** Bukan lagi "tiap halaman di atas 5 widget", melainkan: **tiap halaman harus berisi minimal 1 chart.** Jumlah kartu tidak lagi jadi dasar kegagalan.

Konsekuensi ukur: kartu katalog `kpi-kartu`, `kpi-target`, `papan-isu`, `tabel-status`, `narasi-insight` **bukan chart** walau punya `chartId`. Predikat = `type not in {kpi, narasi, table}`.

### Verdict ulang semua halaman terukur (aturan baru)

| dashboard | asal | chart per halaman | verdict |
|---|---|---|---|
| `dash-1793754712784` | template baru `tpl-bagian-rapat` | Executive Summary **0**, Kinerja Operasional 3, Keuangan & Biaya 2, Isu & Action Plan **0**, Target & KPI 2027 **0** | **GAGAL 3/5 slide** |
| `dash-1793755903185` | asisten "3 chart" (builder) | Ringkasan 3 | **LULUS** |
| `dash-1793699759367` | asisten prompt umum (`8b186f7`) | 2 / 4 / 3 / 2 / 2 | **LULUS 5/5** |
| `dash-1793698827682` | asisten 3 halaman berpenanda (`8b186f7`) | Keuangan **0**, Operasional 2, Pelayanan 3 | **GAGAL 1/3** |
| `dash-1793632442112` | asisten + suntingan user | 1 / 2 / **0** / 1 / 1 / **0** | **GAGAL 2/6** |
| `dash-1793753991414` | template lama `tpl-ringkasan` | 4 / 1 / **0** | **GAGAL 1/3** |
| `dash-1793754171285` | jalur widget ("Buat 1 chart…") | [tanpa `halaman[]`] 1 chart | lulus aturan baru, **tetap GAGAL R-2** (`chartId` kosong) |
| `dash-1793755223958` | jalur widget ("Buat 3 chart…") | [tanpa `halaman[]`] 1 chart | sama — dan **jumlah 3 tidak terpenuhi** |

Isi slide yang membuat deck gagal, supaya jelas untuk developer:
- **Executive Summary** = 6 × `kpi` (`kpi-kartu`) — 0 grafik.
- **Isu & Action Plan** = 2 × `table` (`papan-isu`, `tabel-status`) — 0 grafik.
- **Target & KPI 2027** = 6 × `kpi` (`kpi-target`) + 1 `narasi` (`narasi-insight`) — 0 grafik.

### Yang berubah untuk ronde berikutnya
- Kriteria terima R-1 baru = **≥1 chart per halaman/slide**; temuan "halaman <6 widget" tidak lagi dilaporkan.
- Prioritas perbaikan developer menjadi: **(a)** N-2 & N-3 (syarat redeploy), **(b)** deck `tpl-bagian-rapat` + template lama yang punya slide/halaman tanpa satu pun grafik, **(c)** N-1 routing "buat N chart".
- Harness QA yang saya pakai akan memakai predikat chart baru ini mulai ronde depan (`type not in {kpi,narasi,table}`), jadi angka "chart" lintas ronde di laporan-laporan lama tidak sebanding langsung dengan ronde ini.
