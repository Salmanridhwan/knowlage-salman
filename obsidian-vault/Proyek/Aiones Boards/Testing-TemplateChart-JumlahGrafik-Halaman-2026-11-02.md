# Hasil Testing — Template Chart, jumlah grafik, dan isi per halaman

Aiones Boards · QA/testing saja (tidak ada perubahan kode produksi) · 2026-11-02
HEAD teruji: `46760e9` (build UI `index-Cv20Iunz.js`) · Produksi berjalan: `e583358`

## 0. Lingkup & metode

Tiga hal yang Anda tanyakan diuji:

| # | harapan Anda | cara uji |
|---|---|---|
| R-1 | tiap halaman **di atas 5** widget | baca konstanta batas + hitung isi dashboard hasil asisten (`data/db.json`) |
| R-2 | chart asisten **tidak membuat baru**, semuanya ambil dari Template Chart | inventaris `chartId` per widget + telusuri fungsi pemicu + harness frasa prompt |
| R-3 | canvas bisa mengubah **semua / sebagian** chart ke desain template yang tersedia | baca `StyleControls.tsx` ("Gaya Semua") + katalog `chartDefault.ts`/`gayaVarian.ts` |

Metode: `npm test`, `tsc --noEmit`, harness fungsi murni (`npx tsx`), 1× run asisten end-to-end `POST /api/chat` (SSE, 13,4 menit), pembacaan payload tersimpan, inspeksi kode.

---

## 1. R-2 — chart dari Template Chart: **belum terpenuhi**

### 1.1 Faktanya ada dua mode, dipilih dari **teks prompt**

`src/services/builder/susunHalaman.ts:368`:

```
const pilih = opsi.chartTemplate === false && w.rancangan && w.chart
  ? { type: w.type }          // mode "rancangan asisten": bentuk bebas, TANPA chartId katalog
  : pilihChart(w);            // mode "Template Chart": setiap grafik dipetakan ke id katalog
...(pilih.chartId ? { chartId: pilih.chartId } : {})
```

Dokumentasi kodenya sendiri: *"false = grafik memakai rancangan asisten (tanpa chart katalog). Bawaan **true** (perilaku lama): semua grafik dipetakan ke chart katalog."* — tapi di jalur chat sakelarnya **disimpulkan dari kalimat**, `server.ts:3111 → mintaTemplateChart(prompt)`, dan `generate.ts:291` menyetel `bebasBentuk: !mintaTemplateChart(userPrompt)`.

### 1.2 Pengukuran hasil run asisten saya (`dash-1793632442112`)

| halaman | chart | punya `chartId` katalog? |
|---|---|---|
| Ringkasan | line *Tren jumlah pelanggan per tahun* | ❌ tidak |
| Keuangan | combo *Program dan Anggaran* | ✅ `combo-batang-garis` |
| Keuangan | line *Tren pendapatan per tahun* | ❌ tidak |
| Pelayanan Pelanggan | hbar *Pengaduan per kategori* | ❌ tidak |
| Wilayah | bar *Air terjual per wilayah* | ❌ tidak |

**1 dari 4 chart (25%) terikat katalog.** Corroborating: dashboard asisten Anda sendiri **`dash-1793601044649` ("Pijar") = 12 chart, 0 `chartId`** → mode rancangan-bebas, bukan kebetulan satu run.

### 1.3 Frasa mana yang benar-benar memicu mode katalog (harness, 8 varian)

```
A  "...beberapa halaman. Tampilkan perkembangan dan sebarannya, bukan hanya angka tunggal."  -> NONAKTIF
B  "...pakai chart dari Template Chart"                                                      -> AKTIF
C  "...semua grafik mengambil dari template chart yang ada"                                  -> AKTIF
D  "...dengan template chart"                                                                -> AKTIF
E  "...jangan buat chart baru, pakai bentuk dari katalog saja"                               -> NONAKTIF  ⚠️
F  "...5 halaman, tiap halaman lebih dari 5 widget, banyak grafik tren dan sebaran"          -> NONAKTIF
G  "pakai grafik batang dan garis seperti di menu Template Chart"                            -> AKTIF
H  "Buat dashboard BUMD dengan chart katalog"                                                -> AKTIF
```

Pemicunya (`susunHalaman.ts:365`): nama gaya (`pijar/lensa/nadi/kaca/tirta/aurora/neon/blok/bento/koran/…`) **atau** regex `template chart | chart (dari)? katalog|template | (pakai|gunakan|dengan) (template|katalog) | gaya template`.

**Temuan R2-a (false negative yang persis kasus Anda).** Kalimat *"jangan buat chart baru, pakai bentuk dari katalog saja"* **tidak** memicu mode katalog — regex menuntut `pakai` berdempetan dengan `katalog/template`, sedangkan "pakai **bentuk dari** katalog" menyela. Jadi instruksi paling natural untuk keinginan Anda justru diabaikan sistem, dan asisten membuat bentuk chart sendiri.

**Temuan R2-b (tidak ada sakelar UI).** Mode ini hanya bisa dipilih lewat kata-kata di prompt; tidak ada kontrol "pakai Template Chart" di canvas, dan tidak ada preferensi per-instansi. Padahal hasil akhirnya berbeda drastis (bentuk chart & konsistensi gaya).

**Temuan R2-c (katalog cuma setengah terpakai).** `pilihChart()` hanya menjangkau **16 dari 30** id katalog. Yang tidak pernah bisa dihasilkan asisten: `kpi-strip, peringkat, bar-tegak-target, donat-tipis, strip-os, bar-kapsul, area-banding, cincin-progres, air-terjun, sankey-alur, radar-aspek, gauge-kesehatan, peta-panas, treemap-porsi`. (Koreksi: angka awal saya "10 terjangkau" salah karena regex saya tidak menangkap `chartId: a ? 'x' : 'y'`; sudah saya ukur ulang dengan pembacaan badan fungsi penuh.)

---

## 2. R-3 — canvas mengganti desain chart (semua / sebagian)

| kemampuan | status | bukti |
|---|---|---|
| Ganti gaya **semua widget** sekali klik | ✅ ada | `App.tsx:1555` "Gaya Semua" → `StyleControls.tsx` (editor per-widget & modal berbagi satu sumber kontrol) |
| Ganti gaya **sebagian/satu widget** | ✅ ada | tab "Warna & Font" per-widget memakai `StyleControls` yang sama |
| Yang diganti = **Varian gaya**, bukan *bentuk* chart | ⚠️ batasan | grid "Desain Chart" berisi `undefined + VARIAN` = **11 opsi**: Default, Pijar, Lensa, Nadi, Kaca, Tirta, Aurora, Neon, Blok, Bento, Koran → menulis `style.desain`; **tidak** menulis `chartId` |
| Opsi "Rancangan asisten" saat widget punya rancangan | ✅ ada | prop `adaRancangan` (`StyleControls.tsx:29`) menampilkan label itu bila `style.desain` kosong |
| Ganti **bentuk** chart ke template lain dari katalog lewat canvas | ❌ tidak ada | tidak ada pemilih `ChartId` di panel gaya; hanya 30 komponen referensi (`referensi/DashboardAnalitik/Kaca/Operasional.tsx`) yang memakai `chartId=` tetap |

Implikasi gabungan R-2 + R-3: untuk chart hasil "rancangan asisten" (tanpa `chartId`), canvas bisa mengganti **kulit** (palet/gradasi/font) tapi tidak bisa memindahkan chart ke **bentuk** template katalog lain — padahal itu yang Anda minta ("semua chart mengambil dari template chart").

---

## 3. R-1 — isi per halaman "di atas 5"

### 3.1 Batas yang tertanam di kode

| konstanta | nilai | efek |
|---|---|---|
| `MAKS_KPI_PER_HALAMAN` (`susunHalaman.ts:24`) | **4** | plafon KPI per halaman (`potong()` di baris 204-205, 219-220) |
| `MAKS_KARTU_PER_HALAMAN` (`susunHalaman.ts:25`) | **4** | plafon kartu/grafik per halaman |
| `MAKS_KPI_DIMINTA` / `MAKS_KARTU_DIMINTA` (baris 234-235) | 6 / 6 | plafon penempatan saat halaman ditulis eksplisit |
| rationale di komentar | "muat satu layar tanpa digulir" | keputusan desain yang kini bertabrakan dengan harapan Anda |

Plafon keras = **4 KPI + 4 kartu = 8** widget/halaman → "di atas 5" secara teori mungkin, tetapi **tidak** pernah terjadi di data nyata.

### 3.2 Distribusi hasil run asisten

```
Ringkasan               3 widget  (2 KPI + 1 chart)
Keuangan                4 widget  (2 KPI + 2 chart)   <- tertinggi
Operasional & Produksi  2 widget  (2 KPI + 0 chart)
Pelayanan Pelanggan     2 widget  (1 KPI + 1 chart)
Wilayah                 1 widget  (0 KPI + 1 chart)
TOTAL 12 widget / 5 halaman -> rata-rata 2,4 | max 4 | halaman dengan >5 widget: 0
```

Penyebabnya berlapis (semuanya terukur, bukan dugaan):
1. **9 butir masuk `tidakAda`** — data memang tidak terlacak di dokumen (mis. log: *"Tidak ada data tren pengaduan per bulan dalam dokumen"*).
2. **4 butir masuk `ditolak`** — dianggap bukan indikator (`cakupan pelayanan`, `kapasitas produksi terpasang`, `beban usaha`, `jumlah pengaduan pelanggan`).
3. **Dedupe kembar** (`widgetKembar`, skor dua arah ≥ 0,75) membuang chart yang sebenarnya beda makna — lihat §4.
4. **Plafon 4+4** memotong sisanya.

### 3.3 Soal preferensi "lama tapi banyak grafik"

Terukur lintas run, jadi waktu **bukan** pengatur kekayaan hasil:

| run | latensi | halaman | widget | chart |
|---|---|---|---|---|
| `dash-1793584456186` (sebelum fix) | ±4 m 27 s | 5 | 13 | 3 |
| `dash-1793600299875` (`e583358`) | ±9 m 57 s | 2 | 3 | 1 |
| `dash-1793632442112` (`46760e9`, uji ini) | **13 m 24 s** | 5 | 12 | 5 |

Latensi didominasi sapuan RAG (`/extract`, `--max-time 1500`), sementara jumlah widget dibatasi plafon builder + ketersediaan data. Menyambut baik waktu lebih lama **harus** dibarengi menaikkan plafon/lebih banyak butir per halaman; tanpa itu "lama" hanya berarti lebih lama menunggu hasil yang sama sedikitnya. Konsekuensi uji: setiap run penuh memakan 10–15 menit, sehingga satu ronde verifikasi = ±½ jam.

---

## 4. Temuan yang masih terbuka dari ronde sebelumnya (tetap terukur di HEAD ini)

| id | temuan | status |
|---|---|---|
| N-01 | `KATA_UMUM` (`halamanDiminta.ts:30`) membuang `bulan/tahun/tren/jumlah/tingkat/rasio/persentase`, sehingga *"Tren produksi air per **bulan**"* vs *"…per **tahun**"* = skor **1,00** → dianggap kembar, salah satunya dibuang | **terbuka** — membatasi "banyak grafik" |
| N-02 | `dilewati` (`susunHalaman.ts:251,297`) tidak pernah sampai ke pengguna; di log tertulis *"N grafik tidak dirender: angkanya tidak terlacak dokumen"* (menyalahkan dokumen padahal dedupe/plafon) | **terbuka** |
| N-03 | elipsis lolos di `dashboard.description` dan label `chart.xAxis` (`Digitalisasi meter…`, `Ketepatan layanan…`) | **terbuka** |
| N-04 | judul kartu "...(Kualitas Air) **Okt**" — token periode tertinggal di ujung | **terbuka** |
| N-05 | 4× `/extract Timeout` di log, tapi payload `areaSapuanSibuk: 0` & `gagalLayanan: []`; satu-satunya kata "sibuk" di SSE adalah nama field. (Catatan: log juga memuat aktivitas UI Anda, jadi attribusi timeout tidak pasti) | **terbuka** |

---

## 5. Kriteria terima yang saya sarankan (bisa langsung saya uji)

1. **R-2** Dashboard asisten mana pun: **100% widget bertipe chart memiliki `chartId`** dari katalog 30 id (diverifikasi via `data/db.json`, bukan dari tampilan).
2. **R-2** Mode katalog **default aktif**; mode rancangan-bebas hanya bila pengguna memintanya lewat kata kunci yang eksplisit — dan frasa "pakai bentuk dari katalog saja" / "jangan buat chart baru" **termasuk** pemicu (regresi harness 8 varian di §1.3 harus berbalik jadi AKTIF untuk E).
3. **R-3** Panel gaya menambah pemilih **bentuk** (anggota katalog 30 id) per-widget + "terapkan ke semua chart"; uji: ganti 1 chart ke `bar-mendatar-target`, lalu "Gaya Semua" ke `bento`, pastikan `chartId`/`style.desain` tersimpan.
4. **R-1** Dengan prompt multi-halaman PAM JAYA: **≥6 widget per halaman** (mis. plafon jadi 3 KPI + 3 chart minimum, atau 6/6 maksimum) dan **≥3 chart per halaman** selama datanya ada di dokumen.
5. **R-1** Latensi boleh ≥15 menit; yang tidak boleh: halaman dengan **0 chart** (`Operasional & Produksi`) tanpa alasan yang ditampilkan ke pengguna.
6. **N-01** Dua judul chart yang berbeda periode/dimensi (`per bulan` vs `per tahun`; `per kategori` vs `per bulan`) **keduanya terpasang**.
7. Uji developer "tiap halaman punya ≥2 butir grafik" perlu pendulum baru: assert pada **widget terpasang**, bukan `butir` diminta.

## 6. Yang TIDAK saya uji (butuh keputusan/browser Anda)
- Cetak / Simpan PDF (browser headless bersama; fullscreen menjatuhkan tab).
- Alur edit setelah chat (mengubah isi dashboard Anda).
- Run e2e dengan prompt "pakai chart dari Template Chart" — prediksi saya: 4/4 chart akan punya `chartId`, jumlah chart naik, latensi tetap 10–15 menit. Satu run = ±13 menit; tinggal bilang jalan.

## 7. Kondisi pasca-test
- Repo `46760e9`, `git status` **bersih**; QA tidak mengubah kode produksi.
- Artefak QA dihapus (`data/uji-*.ts`, `.uji-body.json`, `.sesi-tmp.txt`, `.uji-secret`, `scripts/mint-sesi.ts`, `.uji-r4-sse.log`). `data/.uji-server.log` (9,5 KB, memuat 4× Timeout) **dipertahankan** sebagai bukti N-05.
- Server dev :3000 hidup (`persistence: mysql`). Dashboard uji: `dash-1793632442112`. Milik Anda tidak disentuh (`Pijar`, bank bjb, Tirta Moedal).
- Produksi **belum** memakai `46760e9`.
