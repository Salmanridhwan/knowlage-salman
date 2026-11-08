---
project: aiones
tipe: laporan-testing
tanggal: 2026-11-02
branch: main
head: c0504e1
peran: QA/testing (tidak mengubah kode produksi)
---

# Laporan Testing — Builder Dashboard (jalur chat/SSE + UI)

**Repo/branch/HEAD:** `C:\Salman\PROJEK\aiones-boards` · `main` · `c0504e1`
**Tanggal uji:** 2026-11-02 (regresi API pagi, uji UI siang setelah `npm run build`)
**Peran:** tester. Tidak ada satu baris kode produksi pun yang diubah; `git status` kosong saat laporan ini dibuat.
**Lingkup:** jalur `POST /api/chat` → dashboard multi-halaman (instansi uji PAM JAYA), lalu render UI: strip halaman, kartu KPI, mode presentasi, modal Bagikan, panel Gaya, dialog Cetak/Ekspor.

## 0. Kondisi lingkungan

| item | nilai |
|---|---|
| Node | v24.15.0 |
| Dev server | `npx tsx server.ts` di `http://127.0.0.1:3000` (dibiarkan berjalan) |
| Health | `status: ok`, `persistence: mysql` |
| MySQL | lokal via Laragon, listening `:3306` (mirror `192.168.100.185:3310` tidak terjangkau saat uji) |
| Unit test | `npm test` → **281 pass / 0 fail** (±8,2 detik) |
| Bundel UI awal | `dist/assets/index-COwhrtZC.js`, dibangun **2026-11-01 18:22** |
| Bundel UI akhir | `dist/assets/index-VWLUfAPZ.js`, dibangun **2026-11-02 09:57** (setelah `npm run build`) |

## 1. Putusan per butir (ringkas)

| butir | status | catatan |
|---|---|---|
| P0-A penolakan berlebihan | ⚠️ sebagian lulus | sinonim (`komposisi→rincian`, `kategori→jenis`, `mutu→kualitas`) bekerja, widget T3 naik 11→13; **7 butir ber-kata "operasional" masih dibuang** (F-01) |
| P0-B `dashboard.widgets` | ✅ **bukan bug payload** — ❌ konsumen salah pakai | perlu pembacaan ulang framing, lihat §2. Sisanya: kop & gerbang menu (F-02, F-03) |
| P0-C jumlah widget di balasan | ✅ lulus | sumber `jumlahFinal`; T3 "13 widget di 5 halaman" cocok kanvas |
| P1-4 klasifikasi "layanan sibuk" | ❌ belum lulus (buta) | `gagalLayanan` kosong padahal log mencatat 3× `[rag] /extract gagal: Timeout` (F-08) |
| P2-D label periode | ❌ belum lulus | string ter-truncasi tersimpan + dua jalur label tidak seragam (F-06) |
| Ekspor multi-halaman (dokumen eksekutif) | ✅ lulus **di HEAD** | 13 indikator + 5 berkas sumber; kegagalan sebelumnya karena bundel lama (F-09) |
| Mode presentasi 5 halaman | ✅ lulus | counter 2/5→5/5, grafik tergambar, 0 galat konsol |
| Modal Bagikan | ✅ lulus | ShareModal "Akses Tampilan Publik Aman / Read-Only", sesi aman |
| Panel "Gaya Semua" | ✅ lulus | 5 kartu halaman aktif, 12 desain chart, pratinjau langsung |
| Bug lama: angka tetangga | ✅ lulus | 0 kartu bersatuan salah kelas |
| Bug lama: judul echo RAG | ⚠️ tersisa elipsis | "Sampel memenuhi baku mutu (Kualitas Air)…" masih lolos (F-07) |

## 2. Koreksi framing penting (baca ini sebelum mengerjakan F-02)

Arsitektur resmi sudah didokumentasikan di `src/services/dashboard/halaman.ts:5-14`:

> `Dashboard` tetap menyimpan field lama (`widgets`, `replika`, `tataLetak`, `globalFilters`, `presentasi`) sebagai **PROYEKSI halaman yang sedang dibuka**… `halaman[]` adalah sumber kebenaran. Field lama hanya cermin halaman aktif.

Konsekuensinya, laporan yang menyebut "`dashboard.widgets` kehilangan halaman 2–5 (bug di `server.ts:3093`)" **perlu dibaca ulang**: saat generasi, `halamanAktifId = hlm-1` sehingga menulis halaman pertama ke `widgets` adalah perilaku yang benar menurut kontrak.

Bukti bahwa payload API utuh (dibaca via `GET /api/dashboards` dan `GET /api/dashboards/:id`, sesi admin instansi uji):

```
dash-1793584456186  n halaman: 5  widget/halaman: [2,5,2,1,3]  top-level: 2  halamanAktifId: hlm-1
```

Dan fungsi agregator sudah benar — diuji terhadap objek runtime hasil unduhan UI:

```
daftarHalaman()  : 5 halaman
tulisProyeksi()  : 2+5+2+1+3
semuaWidget()    : 13 widget   (id duplikat: 0)
```

**Jadi yang harus diperbaiki bukan payload, melainkan konsumen yang memperlakukan proyeksi sebagai total.**

## 3. Temuan detail

### F-01 · P0-A · Butir uang yang mengandung kata "operasional" salah kelas satuan — **P0**

**Gejala.** Kartu tidak dibuat, lalu balasan chat menuduh permintaan pengguna: *"Ada angka di dokumen tetapi bukan indikator yang diminta"*. Data sebenarnya ada di dokumen sumber.

**Bukti data sumber.** `pam-jaya-keuangan-kpi-bulanan-okt-2026.md`: *"Nilai Beban Operasional Januari sampai Oktober 2026 sebesar Rp 968,4 miliar terhadap pagu Rp 1.010,0 miliar."*

**Akar.** `satuanUntukButir()` di `src/services/builder/halamanDiminta.ts` (area baris 323) mencocokkan kata `rasio` **tanpa batas kata** → `ope·rasio·nal` ikut kena → kelas dipaksa `persen` sebelum cabang `uang` → `validasiDataButir()` menolak kartu `Rp miliar`.

**Hasil pengukuran (harness sementara terhadap fungsi aslinya):**

| butir | hasil aktual | seharusnya | verdict |
|---|---|---|---|
| beban operasional | `["persen"]` | uang | ❌ |
| biaya operasional | `["persen"]` | uang | ❌ |
| pendapatan operasional | `["persen"]` | uang | ❌ |
| arus kas operasional | `["persen"]` | uang | ❌ |
| belanja operasional | `["persen"]` | uang | ❌ |
| ongkos operasional | `["persen"]` | uang | ❌ |
| jumlah operasional harian | `["persen"]` | bilangan | ❌ |
| `jam operasional harian` | `["waktu","persen"]` | waktu | ✔ (masih memuat waktu) |
| beban pokok / biaya pemeliharaan / pendapatan usaha / laba bersih | `["uang"]` | uang | ✔ kontrol |
| tingkat pelayanan / kepatuhan mutu air | `["persen"]` | persen | ✔ kontrol |

Catatan jujur: `rasio lancar` → `persen` **bukan** temuan. Kata `rasio` pada `halamanDiminta.ts:33` adalah daftar kata kunci, bukan enum satuan.

**Dampak.** Setiap dokumen BUMD keuangan (lapangan: beban/biaya/pendapatan/arus kas operasional) kehilangan kartu — ini jalur paling sering dipakai pelanggan.

**Arah perbaikan (untuk developer, bukan instruksi).** Batasi pola dengan word boundary (`\brasio\b`) dan pastikan cabang `uang` dievaluasi sebelum kelas persen; tambah uji unit berisi 7 butir di atas sebagai kasus regresi.

**Repro.** Kirim `data/.uji-t3.json` (prompt 5 halaman / 18 indikator) ke `/api/chat`, atau jalankan `satuanUntukButir('beban operasional')`.

### F-02 · UI · Kop dashboard menulis jumlah halaman aktif sebagai total widget — **P2**

`src/App.tsx:1512`

```tsx
{activeDashboard.widgets.length} widget
```

Dashboard 13 widget / 5 halaman menampilkan **"2 widget"** (hanya 2 kartu milik hlm-1). Angka itu juga yang dilihat user di daftar/judul saat berbagi layar.

**Repro:** buka `http://localhost:3000/#/v/workspace/d/dash-1793584456186` → kop = "2 widget", sedangkan footer strip halaman sudah benar (per halaman: 2/5/2/1/3).
**Saran:** gunakan `semuaWidget(activeDashboard).length`, atau ubah label menjadi "widget di halaman ini".

### F-03 · UI · Gerbang menu & tombol berbasis proyeksi — **P2**

- `src/App.tsx:1287`: `{activeDashboard && (activeDashboard.widgets?.length || 0) > 0 && (… Mode Presentasi …)}` — Mode Presentasi (dan item ekspor di sekitarnya) bergantung pada **halaman yang sedang dibuka**, bukan isi dashboard.
- Tombol "Gaya Semua" (`App.tsx` ~1535-1545) memakai kondisi `activeDashboard?.widgets?.length` yang sama untuk `disabled` + tooltip.

**Risiko konkret:** dashboard yang halaman pertnya masih kosong (halaman 2–5 terisi) kehilangan aksi presentasi/gaya. Belum bisa direproduksi dengan data yang ada (semua dashboard uji punya ≥1 widget di hlm-1), jadi ini **cacat laten** berbasis pembacaan kode.
**Saran:** gerbang berbasis `semuaWidget()` / `daftarHalaman()`.

### F-04 · UI · Satu kartu menampilkan dua delta berbeda — **P2 (baru)**

`src/components/widgets/KpiCard.tsx:216-241` mencetak `delta` (diformat `+x,y%`) **dan** `deltaLabel` (teks apa adanya dari dokumen) berdampingan. Hasil render nyata (halaman Keuangan, bundle HEAD):

```
Pendapatan usaha Rp 3.184,72 miliar  →  "+8,2%"  +  "+8,21%"
Laba             Rp 214,8 miliar     →  "+12,4%" +  "naik 12,4 persen"
Beban / Arus kas (tanpa delta)       →  bersih
NRW              43,85 %             →  "-3,9%"  +  "turun 1,77 poin persentase"
```

Dua angka dengan presisi berbeda untuk hal yang sama memancing pertanyaan di forum Board.

**Saran:** pilih satu representasi — `deltaLabel` sebagai pengganti `delta` bila ada, atau format `delta` dan buang `deltaLabel`. Untuk NRW bedakan istilah: persen vs poin persentase harus eksplisit, bukan berdempetan.

### F-05 · UI/ekspor · Kolom "Nilai Capaian" chart = titik data terakhir mentah — **P2 (baru)**

`src/components/ExportModal.tsx:137`

```tsx
{String(w.kpi?.value ?? w.chart?.series[0]?.data.slice(-1)[0] ?? '-')} {w.kpi?.unit || ''}
```

Isi tabel di dokumen resmi "Rekapitulasi Indikator Utama" (13 baris, HEAD):

```
Komposisi beban                ~ bar  ~ 52.4      (tanpa unit, tanpa format)
Jumlah pelanggan per wilayah   ~ hbar ~ 161380    (harusnya 161.380 + unit)
Tren keluhan per kategori      ~ line ~ 268
```

Angka chart disajikan seolah itu nilai indikatornya. **Saran:** untuk tipe chart, tulis label yang jujur ("lihat grafik", atau rentang/total) atau keluarkan dari rekap; bila tetap memakai titik terakhir, format id-ID + sertakan unit.

### F-06 · P2-D · Label periode tidak seragam dan ter-truncasi sejak penyimpanan — **P2**

Isi field `periode` pada dashboard uji HEAD (per kartu):

```
Ringkasan : '2024'          '2024'
Keuangan  : '2024'          'Januari…'   'Januari…'   'Oktober 2026'   ''  (bar)
Operasio… : '2024'          '2024'
Wilayah   : ''  (hbar)
Kualitas  : 'Oktober 2026'  'Januari–Okt…'  ''  (line)
```

Tiga masalah:
1. **Ellipsis baked-in.** `'Januari…'` dan `'Januari–Okt…'` tersimpan apa adanya di `db.json` (bukan pemotongan CSS) → tahun hilang permanen, tidak bisa dipulihkan di UI. Kemungkinan besar string mentah keluar dari LLM/ekstraksi dan tidak dinormalisasi: `server.ts:1951` dan `2616` melewatkan `periode: d.periode` tanpa `slice`, jadi tidak ada pemotong lokal.
2. **Dua jalur label.** `src/services/builder/generate.ts:329` menormalkan **`subtitle`** via `labelPeriodeSumber()` (`halamanDiminta.ts:371`) → `'Okt 2026 · pam-jaya-keuangan-kpi-bulanan-okt-2026.md'`, sementara `periode` dibiarkan mentah → dua tampilan untuk satu fakta.
3. **Filter periode tidak cocok isi.** `globalFilters.periode = '2026-Q1'` tidak sama dengan nilai kartu mana pun; chip filter hanya menawarkan **"2024"** (dibangun dari kartu halaman aktif) sehingga pilihan filter menyesatkan, dan kartu chart (`periode: ''`) tak tersaring.

Catatan klarifikasi: label `'2024'` **benar secara fakta** — kartu itu bersumber `Laporan-Tahunan-PAM-JAYA-2024.pdf` (mis. sitasi hal. 6: *"Jumlah pelanggan pada akhir 2024 tercatat 951.640 sambungan…"*). Yang bermasalah hanya format/normalisasi. Efek lanjutan: halaman "Keuangan" mempertemukan pendapatan FY2024 (`3.184,72`) dengan beban YTD Okt-2026 (`968,4`) berdampingan tanpa penanda periode yang konsisten — berisiko dibandingkan apple-to-orange.

**Saran:** normalkan `periode` lewat satu fungsi yang sama dengan `subtitle` (misal `labelPeriodeSumber`) **sebelum** persist; tolak ellipsis di string data; bangun opsi filter dari `semuaWidget()` lintas halaman; tetapkan aturan saat halaman campuran periode (tampilkan badge periode per kartu, yang kini ada, dan jangan biarkan filter global menyiratkan satu periode).

### F-07 · Judul kartu ter-ellipsis tersimpan — **P3 (sisa bug lama)**

Contoh nyata di HEAD: `"Sampel memenuhi baku mutu (Kualitas Air)…"` (13 karakter terakhir hilang, termasuk konteks). `— dasar:` sudah tidak muncul (perbaikan bekerja), tapi elipsis masih lolos dari normalisasi judul. Sarah: buang elipsis/`…` saat sanitasi judul, atau potong dengan batas kata + simpan judul lengkap di field lain.

### F-08 · P1-4 · Bucket "layanan sibuk" tidak pernah terisi — **P1**

**Gejala.** Log server mencatat:

```
3× [rag] /extract gagal: Timeout
```

tetapi `genResult.laporanButir.gagalLayanan` kosong, sehingga balasan menggiring user menyimpulkan "dokumen tidak memuat datanya" — padahal layanan RAG sedang gagal. Ini kegagalan klasifikasi, bukan angka.

**Akar.** `valid.alasan` hanya masuk `logSummary` yang **tidak** dicetak dan tidak dikirim di SSE; jalur pemetaan galatan HTTP/timeout tidak memisahkan 429/timeout dari "tidak ditemukan".

**Status pengujian.** Tidak bisa saya pancing dari luar tanpa mengubah kode → **butir ini belum terverifikasi**, bukan "sudah benar". Butuh salah satu: injeksi kegagalan (mock RAG mengembalikan 429/timeout) di uji unit/integrasi, atau pintu masuk `/extract` dengan `fetch` timeout pendek.

**Saran:** klasirkan `err.status in (408, 429, 502, 503, 504)` / `TimeoutError` ke `gagalLayanan`, dan tampilkan "3 indikator gagal diambil karena layanan sibuk" alih-alih masuk keranjang "tidak ada di dokumen".

### F-09 · Proses/deploy · Uji UI tanpa `npm run build` mengukur kode lama — **P1 (proses)**

- `package.json` → `"dev": "tsx server.ts"` (tidak ada Vite dev server).
- `server.ts:6629` → `if (process.env.NODE_ENV === 'production' || distExists)` lalu `express.static(folderDist(), …)`.
- Peringatan yang sudah tertulis di kode, `server.ts:483`: *"Keduanya tidak selalu kompak — pernah `dist/` tertinggal berhari-hari"*.

Bukti konkret hari ini: `dist/` terakhir dibangun **1 Nov 18:22**, sedangkan commit `c0504e1` (*"Builder halaman: kurangi penolakan berlebih, **hitungan widget lintas halaman**"*) masuk **1 Nov 23:12**. Selama ~5 jam, UI lokal menjalankan kode pra-perbaikan. Tanpa build, tester (dan developer) menyimpulkan F-05/ekspor "hanya memuat halaman aktif" — padahal sumbernya sudah benar:

| bundel | baris tabel rekap ekspor |
|---|---|
| `index-COwhrtZC.js` (1 Nov 18:22) | **2** (hanya halaman aktif) |
| `index-VWLUfAPZ.js` (2 Nov 09:57, HEAD) | **13** ✅ |

**Saran (bukan kode produk):** tambahkan naskah `"dev:ui": "vite"` atau `"prestart": "npm run build"`, dan tulis aturan "build sebelum uji UI" di README/CONTRIBUTING.

## 4. Yang lulus dan tervalidasi (bukti positif)

**Regresi API/SSE (instansi uji PAM JAYA, dokumen Okt-2026 + Laporan Tahunan 2024):**

| kasus | hasil | dashboard | latensi |
|---|---|---|---|
| T4 adversarial 3 halaman (Kepegawaian, Keuangan, Lingkungan & CSR) | 2 halaman, 3 widget, 8 sitasi | `dash-1793584024261` | ±9m57s (cache mati) |
| T3 5 halaman / 18 indikator | 5 halaman, **13 widget**, 14 sitasi, balasan "13 widget di 5 halaman" | `dash-1793584456186` | ±4m27s (cache hangat) |

**Determinisme nilai (T3 run ke-2 vs run malam sebelumnya), 13/13 kartu identik persis:**
`951.640` · `69,12%` · `3.184,72` · `968,4` · `214,8` · `24,8` · `43,85%` · `376.887.150` · `2.910` · `99,2%`

**Drift non-nilai yang masih terjadi antar-run** (laporkan sebagai drift, bukan salah angka): tipe chart "Komposisi beban" `donut` → `bar`; kapitalisasi judul "Tingkat Kehilangan Air (NRW)" → "NRW"; field `periode` bergeser.

**Uji UI pada HEAD (bundle baru, tanpa galat konsol di semua langkah):**

| fitur | hasil terukur |
|---|---|
| Strip halaman | 5 tab: Ringkasan · Keuangan · Operasional dan Produksi · Wilayah · Kualitas dan Keluhan, penghitung per halaman benar (2/5/2/1/3), `1/5` |
| Render per halaman | Keuangan 1 canvas (914×105) · Operasional 0 canvas (KPI only) ✔ · Wilayah 1 canvas (914×263) · Kualitas 1 canvas (914×105) |
| Mode presentasi | `halaman 1..5 dari 5` maju, tombol `←` disabled di slide 1, `→` disabled di slide 5, canvas 1556×346 / (tanpa) / 1218×413 / 1218×180 |
| Menu `⋯` "Aksi lainnya" | berisi: Mode Presentasi, Cetak / Ekspor, Bagikan Tautan, Hapus Dashboard |
| Dialog ekspor | 13 baris indikator, 5 "Berkas:" sitasi, tombol: Unduh JSON Spec / Tutup / Cetak · Simpan PDF |
| "Unduh JSON Spec" | objek utuh: 5 halaman, widget/halaman `[2,5,2,1,3]`, `halamanAktifId` mengikuti halaman aktif, top-level = proyeksi |
| Modal Bagikan | terbuka normal, mode Read-Only, sesi tidak hilang |
| Panel "Gaya Semua" | terbuka, "5 kartu · perubahan langsung terlihat", scope "Semua grafik", 12 desain chart |
| Galat konsol | `[]` di seluruh langkah (risiko kanvas kosong tidak muncul) |

## 5. Belum teruji / terblokir (silakan lanjutkan atau tandai terima)

1. **Cetak / Simpan PDF sungguhan** — `window.print()` tidak bisa divalidasi di browser headless bersama: tab aktif berpindah ke situs lain di antara panggilan, dan masuk presentasi (fullscreen) menjatuhkan tab ke `about:blank`. Satu PDF hasil `Page.printToPDF` yang saya dapat ternyata cetakan kanvas (dialog belum terbuka), jadi **tidak ada klaim**. Perlu dijalankan manual oleh pemilik.
2. **P1-4** — lihat F-08, butuh injeksi galatan.
3. **Alur edit setelah chat** (tambah/hapus/geser widget, ganti nama halaman, simpan) — belum disentuh.
4. **Instansi selain PAM JAYA** dan dashboard bertemplate (`replika`) — belum disentuh.
5. **Dashboard uji milik non-target tidak diubah sama sekali:** "Dashboard Baru PT Bank…", "Kinerja bank bjb Tahun…", "Kinerja Perumda Tirta…".

## 6. Cara merepro cepat untuk developer

```bash
cd C:\Salman\PROJEK\aiones-boards
git rev-parse --short HEAD          # c0504e1
npm test                            # 281 pass / 0 fail
npm run build                       # WAJIB sebelum uji UI (F-09)
npx tsx server.ts                   # :3000, cek GET /health -> persistence: mysql
# sesi lokal tanpa mengetik sandi (lihat skill aiones-boards-dev):
npx tsx scripts/mint-sesi.ts <email-admin-instansi-uji> > data/.sesi-tmp.txt
curl -s -o /dev/null -w '%{http_code}\n' -H "Cookie: aionesboard_session=$TOKEN" http://127.0.0.1:3000/api/me
# UI:
start http://localhost:3000/#/v/workspace/d/dash-1793584456186   # 5 halaman / 13 widget
```

F-01 bisa diverifikasi tanpa server: panggil `satuanUntukButir('beban operasional')` → `["persen"]`.

## 7. Kriteria terima untuk ronde berikutnya

- **F-01:** 7 butir "operasional" menghasilkan kartu uang (Rp miliar) dan tidak muncul di keranjang "bukan indikator yang diminta"; ada uji unit untuk ketujuhnya.
- **F-02/F-03:** kop menulis **13 widget** untuk dashboard 5 halaman; Mode Presentasi & "Gaya Semua" tetap tersedia walau halaman aktif kosong.
- **F-04:** satu kartu hanya menampilkan satu delta (atau keduanya bernilai identik).
- **F-05:** baris chart pada dokumen ekspor tidak lagi berupa angka mentah tanpa unit.
- **F-06:** tidak ada `…` di field `periode`; chip filter menawarkan semua periode lintas halaman; `subtitle` dan `periode` konsisten.
- **F-07:** judul kartu tidak mengandung elipsis.
- **F-08:** dengan RAG yang dipaksa timeout, balasan menyebut "gagal diambil (layanan sibuk)" dan `gagalLayanan` terisi.
- **F-09:** dokumentasi/naskah npm sehingga uji UI tidak mungkin menjalankan bundel lama.

## 8. Kondisi lingkungan setelah pengujian

- Dev server **dibiarkan berjalan** di `:3000` (`persistence: mysql`) agar Anda bisa menghapus dashboard uji dari UI.
- `dist/` kini = HEAD (`index-VWLUfAPZ.js`). Ini artifact build, bukan perubahan kode; `git status` tetap kosong.
- Artefak uji **sudah dibersihkan**: `scripts/mint-sesi.ts`, `data/.sesi-tmp.txt` (token sesi, setara login penuh — nilainya tidak pernah ditulis di laporan ini), `data/uji_*`, `data/.uji-*`, unduhan `*_Spec.json`, dan PDF percobaan.
- **14 dashboard uji PAM JAYA masih tersimpan** dan menunggu dihapus manual dari UI (keputusan Anda sebelumnya: hapus sendiri, bukan lewat API):
  `dash-1793535733449`, `dash-1793541245788`, `dash-1793543516199`, `dash-1793544532639`, `dash-1793544862831`, `dash-1793545166078`, `dash-1793547371851`, `dash-1793547683804`, `dash-1793547880377`, `dash-1793550883643`, `dash-1793551127031`, `dash-1793551483052`, `dash-1793584024261`, `dash-1793584456186`.
