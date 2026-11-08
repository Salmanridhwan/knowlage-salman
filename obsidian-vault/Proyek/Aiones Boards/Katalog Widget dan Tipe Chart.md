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

## Terkait

[[Aiones Boards]]
