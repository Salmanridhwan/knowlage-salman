# Verifikasi commit `46760e9` — "Dashboard asisten: grafik sapuan tidak dibuang, segmen PDAM lebih banyak grafik"

QA tester · 2026-11-02 · reviewer: Qwen3.8 (peran: testing, tidak mengubah kode produksi)

## Ringkasan

| klaim commit | verdict | bukti |
|---|---|---|
| Grafik hasil sapuan yang tak cocok butir tidak lagi dibuang, tapi masuk halaman sesuai topiknya | ✅ **LULUS** | harness 18/18 + terbukti end-to-end: chart **"Program dan Anggaran (anggaran dalam Rp miliar)"** masuk halaman *Keuangan* padahal tidak pernah diminta |
| Tiap halaman segmen PDAM punya ≥ 2 butir grafik | ⚠️ **LULUS di level daftar butir, SEBAGIAN di level hasil nyata** | uji developer lulus (memeriksa `butir`); hasil run nyata: Ringkasan 1 grafik, Keuangan 2, Operasional **0**, Pelayanan 1, Wilayah 1 |
| Tidak ada regresi perbaikan sebelumnya (F-01, F-06) | ✅ **LULUS** | `beban operasional`/`arus kas operasional` → uang, `cakupan pelayanan` → persen; `globalFilters.periode` = "Semua"; `areaSapuanSibuk` tetap ada di payload |

Regresi: `npm test` **292 lulus / 0 gagal** (sebelumnya 290, +2 uji baru). `tsc --noEmit` bersih. Build UI menghasilkan hash **sama** (`index-Cv20Iunz.js`) → perubahan murni jalur server, sehingga **produksi perlu redeploy** agar fix berlaku (live masih `e583358`).

## Data run end-to-end (asisten chat, `POST /api/chat`)

Prompt: *"Buatkan dashboard kinerja PDAM PAM Jaya dalam beberapa halaman. Tampilkan perkembangan dan sebarannya, bukan hanya angka tunggal."* → jalur `SEGMEN_PDAM` (tanpa daftar butir eksplisit).

- Dashboard: **`dash-1793632442112`** · "Kinerja Terpadu — Perumda Air Minum Jaya (PAM JAYA)"
- Latency: **802,97 s (13,4 menit)** · 5 halaman · 12 widget (7 KPI + 5 grafik)
- `laporanButir`: `tidakAda` 9 · `ditolak` 4 · `gagalLayanan` [] · `areaSapuanSibuk` 0
- Susunan: Ringkasan (2 KPI + 1 grafik) · Keuangan (2 KPI + 2 grafik) · Operasional & Produksi (2 KPI + **0 grafik**) · Pelayanan Pelanggan (1 KPI + 1 grafik) · Wilayah (1 grafik)
- Periode bersih (`2024`, `Okt 2026`, `2025`, `2026`) — F-06 bertahan.

Pada run ini kegagalan butir didominasi **data memang tidak ada di dokumen** (mis. log: `desain.alasan: "Tidak ada data tren pengaduan per bulan dalam dokumen"`), bukan dedupe. Jadi tambahan butir baru pada `SEGMEN_PDAM` sebagian besar jatuh ke `tidakAda`.

## Temuan baru (untuk developer)

### N-01 — `widgetKembar` menyapu pembeda periode/dimensi (risiko grafik beda makna dibuang)
`KATA_UMUM` (`src/services/builder/halamanDiminta.ts:30`) membuang token `tren, bulan, tahun, jumlah, tingkat, rasio, persentase, total, nilai, data, grafik, chart` — lalu `widgetKembar` (baris 290) dianggap kembar bila skor dua arah ≥ 0,75.

Terukur (harness, judul realistis):

```
Tren produksi air per bulan  vs  Tren produksi air per tahun     skor 1,00 -> KEMBAR (salah: ini dua chart beda)
Tren pengaduan per kategori  vs  Tren pengaduan per bulan        skor 1,00 -> KEMBAR
Tren jumlah pelanggan per tahun vs Komposisi pelanggan per golongan          -> KEMBAR
NRW (kehilangan air) per bulan vs Tingkat Kehilangan Air per bulan -> KEMBAR (benar, sinonim)
Sambungan per wilayah vs Cakupan pelayanan per wilayah  skor 0,50 -> tetap (benar)
```

Dampak langsung ke fitur baru ini — dengan 2 butir grafik diminta per halaman:

```
Ringkasan              terpasang 1/2  (komposisi pelanggan per golongan dibuang)
Pelayanan Pelanggan    terpasang 1/2  (tren pengaduan per bulan dibuang)
Operasional & Produksi terpasang 2/2  ✓
```

Saran: jangan buang token periode/dimensi (`bulan`, `tahun`, `kategori`, `golongan`, `wilayah`) saat membandingkan **sesama grafik**, atau kecualikan pairing yang `chartId`/dimensinya berbeda. Uji regresi yang ada memeriksa **daftar butir**, bukan **hasil pemasangan** — tambahkan assert "≥2 widget bertipe chart terpasang".

### N-02 — widget yang dibuang tidak punya jejak ke pengguna
`bagiHalamanDiminta` mengembalikan `dilewati` (`susunHalaman.ts:251,297`), tetapi `susunDashboardBerhalaman` hanya mengembalikan `{title, halaman, halamanKosong}`; `laporanButir` hanya mencatat level *butir*. Yang muncul di log malah berbunyi "N grafik tidak dirender: **angkanya tidak terlacak dokumen**" — menyalahkan dokumen padahal penyebabnya dedupe/kapasitas. Tolong surfaced `dilewati` (sebutan + alasan kelasnya: kembar / penuh / tanpa halaman) ke payload debug.

### N-03 — elipsis masih lolos di dua tempat baru (lanjutan F-07)
Run ini menghasilkan 3× `\u2026`:
- `dashboard.description`: "…belanja modal**…**"
- `chart.xAxis[3]` = `Digitalisasi meter…`, `chart.xAxis[4]` = `Ketepatan layanan…` (label sumbu kategori pada chart *Program dan Anggaran*)

Kriteria terima F-07 dulu menyebut judul & periode, jadi ini keputusan Anda — tapi secara tampilan sama saja menyesatkan.

### N-04 — token periode menempel di judul kartu
Judul: **"Sampel memenuhi baku mutu (Kualitas Air) Okt"** dengan subtitle "Okt 2026 · pam-jaya-rinci-okt-2026.md". `potongJudul` menghapus "2026" dari judul tapi menyisakan "Okt". Harapnya: `Sampel memenuhi baku mutu (Kualitas Air)`.

### N-05 — timeout `/extract` dilaporkan sebagai "tidak ada di dokumen", bukan "layanan sibuk" (lanjutan F-08)
Dalam jendela run ini log memuat 4× `[rag] /extract gagal: Timeout`, namun payload saya: `areaSapuanSibuk: 0`, `gagalLayanan: []`, dan satu-satunya kata "sibuk" di SSE adalah **nama field** — pengguna tidak diberi tahu. Kemiringsan yang saya lihat: tiap baris Timeout diikuti "N grafik tidak dirender: angkanya tidak terlacak dokumen". Catatan kejujuran: log tersebut juga memuat aktivitas UI Anda (`dash-1793631473152` dibuat bersamaan), jadi attribusi 4 timeout ke run saya tidak pasti — tapi `areaSapuanSibuk: 0` pasti dari payload run saya.

## Yang masih terblokir lingkungan
- **Cetak / Simpan PDF** dari UI (browser headless bersama; presentasi fullscreen menjatuhkan tab). Perlu browser interaktif Anda.

## Repro

```bash
# regresi + tipe
npm test && npx tsc --noEmit

# harness kembar & penempatan (artefak QA, hapus setelahnya)
npx tsx data/uji-kembar.ts

# end-to-end asisten (butuh sesi; lihat catatan mint di bawah)
curl -s -N -H "Content-Type: application/json" -H "Cookie: aionesboard_session=$T" \
  --data @data/.uji-body.json http://127.0.0.1:3000/api/chat
```

Catatan QA: mint sesi lokal harus memakai field **`userId`** (kontrak `SessionPayload`) dan secret yang sama dengan server (`SESSION_SECRET` env > secret dari DB > konstanta dev). Body `/api/chat` memakai field **`prompt`** (bukan `message`).

## Kriteria terima usulan untuk ronde berikutnya
1. Dua judul chart yang berbeda periode/dimensi (`per bulan` vs `per tahun`; `per kategori` vs `per bulan`) **keduanya terpasang**.
2. Untuk prompt multi-halaman di atas: **≥2 widget bertipe chart** pada halaman yang butir grafiknya tersedia di dokumen; sisanya tercatat dengan alasan yang terlihat.
3. Tidak ada `\u2026` di `description`, `title`, `periode`, **maupun `chart.xAxis`/`series.name`**.
4. Judul kartu tidak menyisakan token periode tunggal ("Okt", "2026") di ujung.
5. `/extract` Timeout menaikkan penghitung "sibuk" **atau** dilaporkan dengan label yang benar-benar berbeda dari "tidak ada di dokumen".

## Kondisi pasca-test
- Repo lokal: HEAD `46760e9`, `git status` bersih (QA tidak mengubah kode produksi).
- Server dev :3000 berjalan dengan MySQL; dijalankan sementara dengan `SESSION_SECRET` acak (khusus uji sesi lokal).
- Dashboard uji bertambah: `dash-1793632442112` (dari run ini). `dash-1793600299875` sudah Anda hapus sendiri.
- Artefak QA (`data/uji-*.ts`, `data/.uji-body.json`, `data/.sesi-tmp.txt`, `data/.uji-secret`, `scripts/mint-sesi.ts`, `data/.uji-r4-sse.log`) dihapus setelah laporan ini dibuat.
