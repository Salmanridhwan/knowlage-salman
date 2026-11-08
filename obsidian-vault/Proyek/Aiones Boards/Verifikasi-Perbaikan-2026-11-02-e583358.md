---
project: aiones
tipe: verifikasi-perbaikan
tanggal: 2026-11-02
head: e583358
peran: QA/testing
---

# Verifikasi perbaikan `e583358` — "Perbaiki temuan QA F-01..F-09"

Diuji setelah `git pull` (HEAD `c0504e1` → `e583358`), `npm test`, `npm run build`, restart server, dan satu run chat end-to-end. Peran tester; `git status` kosong setelah pengujian.

## Ringkasan: 8 lulus, 1 lulus-dengan-catatan

| butir | verdict | bukti terukur |
|---|---|---|
| **F-01** butir "operasional" salah kelas | ✅ **LULUS** | harness `satuanUntukButir`: **17/17 benar**. `beban/biaya/pendapatan/arus kas/belanja/ongkos operasional` → `["uang"]`; `jumlah operasional harian` → `null` (netral, bukan dipaksa persen); kontrol `nrw`, `cakupan layanan`, `rasio lancar`, `tingkat pelayanan` tetap `["persen"]`; `beban pokok`/`laba bersih` tetap `["uang"]` |
| **F-01 end-to-end** | ✅ **LULUS** | chat run baru `dash-1793600299875`: kartu **"Beban operasional" kini dibuat** (periode `Okt 2026`, subtitle `pam-jaya-keuangan-kpi-bulan…`) — dulu dibuang dengan alasan "bukan indikator yang diminta" |
| **F-02** kop "2 widget" | ✅ **LULUS** | UI bundle `index-Cv20Iunz.js`: kop dashboard 5 halaman kini membaca **"13 widget"** (`App.tsx` pakai `semuaWidget(activeDashboard).length`) |
| **F-03** gerbang menu & "Gaya Semua" | ✅ **LULUS** | `App.tsx:1287` dan `disabled` "Gaya Semua" kini bersandar pada `jumlahWidgetSemua`; opsi filter periode/kategori juga dari `semuaWidget(activeDashboard)`, bukan halaman aktif |
| **F-04** delta ganda | ✅ **LULUS** | render nyata: `Pendapatan usaha … +8,21%` (dulu `+8,2%` **dan** `+8,21%`), `Laba … naik 12,4 persen` (dulu juga `+12,4%`), `NRW … turun 1,77 poin persentase` (dulu juga `-3,9%`). Aturan `KpiCard`: bila `deltaLabel` mengandung angka, label dokumen yang dipakai |
| **F-05** "Nilai Capaian" chart mentah | ✅ **LULUS** | tabel ekspor tetap 13 baris; baris chart kini jujur: `Lain-lain: 52,4 Rp miliar (titik terakhir)`, `Jakarta Timur: 161.380 sambungan (titik terakhir)`, `Sambungan baru: 268 tiket (titik terakhir)` — via `nilaiRingkas()` (format id-ID + kategori + unit + penanda) |
| **F-06** periode & subtitle dua jalur | ✅ **LULUS** | satu sumber `periodeWidget()` dipakai `generate.ts:339` **dan** `susunHalaman.ts:366` (+ fallback `tanpaElipsis`). Data baru: `periode` = `2024` / `Okt 2026` / `s.d. Okt 2026`, **tanpa `…`**, dan `subtitle` konsisten. `globalFilters.periode` = **"Semua"** (dulu `2026-Q1` yang tidak cocok kartu mana pun) |
| **F-07** judul berelipsis | ✅ **LULUS** | `potongJudul()` membuang `\u2026`/`...` dan memotong di batas kata + menutup kurung menggantung: `"Sampel memenuhi baku mutu (Kualitas Air)…"` → `"Sampel memenuhi baku mutu (Kualitas Air)"`; `"Pendapatan usaha terhadap pagu anggaran tahun berjalan…"` → `"Pendapatan usaha terhadap pagu anggaran"`. Data baru: tidak ada elipsis di judul kartu |
| **F-08** klasifikasi "layanan sibuk" | ⚠️ **LULUS dengan catatan desain** | run baru: log mencatat 8× `[rag] /extract gagal: Timeout`, dan `laporanButir.areaSapuanSibuk = 2`; balasan benar-benar sampai ke user: *"⚠️ 2 bagian dokumen gagal dibaca karena layanan dokumen sedang sibuk, jadi dashboard mungkin belum lengkap. Minta ulang beberapa saat lagi."* **Tapi `gagalLayanan` tetap `[]`** — kriteria terima saya menyebut field itu; developer memilih butiran pelaporan per **area sapuan** (alasan masuk akal: timeout menimpa wilayah dokumen, bukan satu butir). Gejala yang saya laporkan (user disuruh menyimpulkan "dokumen tidak memuat") sudah hilang |
| **F-09** bundel usang saat uji UI | ✅ **LULUS** | `package.json`: `"dev": "vite build && tsx server.ts"` + naskah baru `"dev:server"`; README memuat blok "Penting untuk uji UI"; `server.ts` menambah `peringatkanBundelUsang()` yang membandingkan mtime `src/` vs `dist/index.html` (tidak muncul lagi setelah build — terverifikasi di log) |

Regresi: `npm test` **290 pass / 0 fail** (281 → 290; bertambah `tests/laporanQaF.test.ts`, `tests/layananSibuk.test.ts`, `tests/rancanganRag.test.ts`, `tests/nilaiRingkas` dsb.).

## Yang masih terbuka (bukan kegagalan perbaikan)

1. **Butir "ditolak" tanpa alasan yang terlihat.** Run baru: `arus kas operasional` & `waktu penyelesaian keluhan` → `tidakAda`; **`jumlah keluhan pelanggan` → `ditolak`**. `valid.alasan` masih hanya masuk `logSummary` (tidak dikirim ke SSE), jadi tester tidak bisa memastikan penolakan itu sah atau sisa salah kelas. Tolong tambahkan alasan penolakan ke payload debug/SSE, atau biarkan saya buktikan dengan harness bila field-nya dibuka.
2. **Presisi delta dokumen vs delta terhitung.** `Laba` menampilkan "naik 12,4 persen" (kata dokumen) menggantikan `+12,4%`; `Pendapatan usaha` menampilkan `+8,21%` (dokumen) — konsisten, tapi `delta` terhitung jadi tak terlihat. Bila Board ingin angka turunan kita, perlu aturan eksplisit (mis. tampilkan `delta` bila selisih dengan label < 0,1 pp).
3. **Cetak / Simpan PDF** — masih belum teruji (kendala lingkungan yang sama: browser dipakai bersama, presentasi fullscreen menjatuhkan tab headless).
4. **Alur edit setelah chat**, **dashboard bertemplate**, dan **instansi selain PAM JAYA** belum masuk cakupan uji.

## Kondisi lingkungan setelah pengujian

- HEAD `e583358`, `git status` kosong.
- `dist/` = HEAD (`index-Cv20Iunz.js`, hasil build 2 Nov 12:1x).
- Dev server dibiarkan berjalan di :3000 (`persistence: mysql`); `.uji-server.log` tetap ada karena dipegang proses (sudah dikosongkan, bukan artefak analisis).
- Artefak uji saya hapus: `scripts/mint-sesi.ts`, `data/.sesi-tmp.txt` (token sesi), `data/uji-f01.ts`, `data/uji-f06-07.ts`, `data/.uji-body.json`, `data/.uji-r3-sse.log`.
- **14 dashboard uji lama sudah Anda hapus** — tersisa 1 dashboard uji baru hasil run verifikasi ini: `dash-1793600299875` (silakan hapus bila tidak diperlukan). Data non-uji (bank bjb, Tirta Moedal, Dashboard Baru) tetap 3 dan tidak disentuh.
