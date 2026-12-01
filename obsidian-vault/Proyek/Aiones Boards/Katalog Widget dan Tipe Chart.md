---
project: aiones
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Katalog Widget dan Tipe Chart

Sumber angka widget harus dari dokumen, bukan angka contoh.

## Dua gerbang tipe chart

Tipe visualisasi harus didaftarkan di dua tempat sekaligus:

- `TIPE_CHART` di `src/components/widgets/WidgetRenderer.tsx`, berisi 27 tipe
- `TIPE_ECHARTS` di `src/components/widgets/ChartEcharts.tsx`, berisi 26 tipe

Kalau lupa salah satu, kartu menampilkan "Tipe widget tidak dikenali" atau kosong tanpa galat. Ini pernah terjadi pada tujuh tipe analitik sekaligus.

Daftar 27 tipe: line, area, bar, hbar, combo, pie, donut, treemap, funnel, waterfall, sankey, scatter, bubble, histogram, boxplot, heatmap, radar, map, gantt, gauge, trend-line, forecast, anomaly, cluster, dekomposisi, skenario, sensitivitas.

Selisih satu: `gauge` ada di `TIPE_CHART` tetapi tidak ada di `TIPE_ECHARTS`, karena gauge dirender komponen lain. Jadi kalau menambah atau memindahkan tipe, bandingkan kedua daftar ini persis, jangan hanya menghitung jumlah.

## Katalog Tambah Widget

`src/components/CatalogModal.tsx` (707 baris). Lima kategori: Semua, Keuangan, Operasional, Pelayanan, Kepatuhan dan Risiko. Setiap kartu menampilkan id, nama, satuan, dan pratinjau chart sungguhan memakai renderer yang sama dengan dashboard.

Angka diambil lewat `POST /api/widgets/ambil-data` dengan skema per fokus: kpi, grafik, tabel, narasi. Ada percobaan kedua dengan pertanyaan yang dibersihkan dari jargon internal BUMD. Kalau dokumen tidak memuat, UI menampilkan pesan gagal dan tidak menambah widget.

## Galeri referensi

Halaman `src/pages/ChartGalleryPage.tsx` (`viewMode='charts'`, lazy load) menampilkan seluruh tipe visualisasi dengan pratinjau bentuk asli. Sumber teks rekomendasinya `src/services/spec/rekomendasiTipe.ts` (340 baris, 29 entri). Tiap entri menjelaskan pertanyaan yang dijawab, kapan dipakai, kapan sebaiknya tidak dipakai, dan contoh indikator BUMD.

Batas tipe analitik mengikuti `SYARAT_TITIK_ANALITIK`. Pratinjau memakai angka contoh dan diberi label, sedangkan penambahan widget ke dashboard tetap lewat katalog yang memakai angka dokumen.

## Gerbang "chart selalu dari Template Chart" (2026-11-08)

Aturan pemilik: setiap chart yang dipakai harus berasal dari Template Chart; bila tidak ada yang cocok, buat entri baru di Template Chart lalu pakai entri itu.

- Gerbang ditaruh di lapisan simpan (`inMemoryDb.createDashboard` / `updateDashboard`), jadi berlaku untuk semua jalur: API, asisten/RAG, impor, `dari-butir`, duplikat, "Pakai Template Ini"
- `src/services/chart/katalogKustom.ts`: chart bawaan dipakai apa adanya; yang belum cocok dibuatkan entri `kustom-…` yang menunjuk `chartDasar` (chart bawaan penggambarnya); bentuk data sama tidak membuat entri kedua
- Entri disimpan di `systemConfig.chartKatalogKustom`, tercatat di Jejak Audit sebagai "Tambah Chart Template", tampil di halaman Template Chart sebagai "Dibuat otomatis dari data" lewat `GET /api/chart/kustom`
- Pencocokan memakai `pilihChart` yang sudah ada, bukan aturan baru

Keadaan tipe 2026-11-08: `WidgetType` **28 tipe**, Template Chart **35 chart**. 19 tipe sudah punya wajah template; 6 wajah sudah ada tapi belum disambung (heatmap→`peta-panas`, radar→`radar-aspek`, waterfall→`air-terjun`, sankey→`sankey-alur`, treemap→`treemap-porsi`, funnel→`corong-pipeline`); 3 tipe baru dibuatkan wajahnya: `map` → `peta-wilayah` (GeoJSON provinsi), `gantt` → `jadwal-gantt` (seri Rencana + Progres), `boxplot` → `kotak-sebaran` (Q1–Q3, median, ekor). Ketiganya tersedia di 12 gaya dan mengambil warna/sudut dari `GayaVarian`, bukan warna baru.

Batas yang disengaja: peta hanya mewarnai provinsi yang namanya cocok dengan GeoJSON, gantt butuh `mulai`/`selesai`, boxplot butuh sampel mentah `chart.boxRaw` — kalau dokumen hanya memberi angka agregat, wajah boxplot tidak dipakai.

Koreksi angka lama: catatan di atas menyebut 27 tipe di `TIPE_CHART` dan 26 di `TIPE_ECHARTS` (keadaan 2026-10-28). Per 2026-11-08 jumlahnya 28 tipe widget; tetap bandingkan kedua daftar persis, jangan hanya menghitung jumlah.

## Terkait

[[Aiones Boards]] · [[Identitas Chart dan Matriks Varian]]
