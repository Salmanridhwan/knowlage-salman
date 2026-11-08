---
project: aiones
tipe: rancangan
status: fase-1-selesai-pratinjau-katalog
tanggal: 2026-10-29
---

# Identitas Chart dan Matriks Varian

Rancangan penyatuan desain grafik Aiones Boards. Tujuannya menghentikan miss konsistensi: selama setiap halaman menulis opsi grafiknya sendiri, tiap template baru pasti melenceng.

## Dua katalog

Chart default adalah chart netral yang sekarang tampil di halaman Template Chart. Template chart adalah chart yang sama tetapi sudah bergaya mengikuti satu template dashboard, yaitu Ringkasan oranye, Analitik biru, Trafik cyan.

## Model satu chart banyak gaya

Satu bentuk grafik punya satu identitas logis, misalnya `bar-tegak-sorot`. Identitas itu ada di keempat katalog dengan data dan perilaku yang sama, hanya gayanya berbeda. Widget menyimpan `chartId`, `varian`, dan tanda `ikutTema`. Dashboard menyimpan `tema` yang jadi varian bawaan. Ganti tema berarti semua widget berpindah wajah tanpa mengambil data ulang. Ganti gaya satu widget hanya memindahkan widget itu.

Matriks wajib lengkap. Kalau ada sel bolong, tes kelengkapan harus gagal supaya lubang tidak ikut rilis.

## Hasil Fase 0

Inventaris penuh ada di repo: `C:\Salman\PROJEK\aiones-boards\docs\fase-0-inventaris-chart.md`, dibuat oleh `scripts/buat-inventaris-fase0.py`.

Angka pokok:

- 20 identitas bentuk grafik dipakai di enam halaman template.
- Matriks 20 identitas x 4 varian sama dengan 80 sel.
- 45 sel sudah ada, 35 sel masih bolong.
- Varian default baru ada untuk 7 identitas, ringkasan 13, analitik 11, trafik 14.
- Halaman Template Chart memuat 31 tipe visualisasi, tetapi yang dipakai template baru 13 tipe dasar.

## Temuan penting

Bentuk khas template seperti `bar-tegak-sorot`, `bar-tegak-target`, dan `bar-mendatar-target` belum punya padanan di kolom default, jadi kolom default harus dibuat lebih dulu.

Tujuh bentuk bukan grafik ECharts, yaitu `kpi-kartu`, `kpi-strip`, `progres-target`, `tabel-ringkas`, `narasi-insight`, `peringkat`, dan `titik-bersumbu`. Ketujuhnya tetap identitas resmi karena ganti tema ikut mengubah kartu, tabel, dan strip narasi.

## Gerbang finalisasi

Status tiap varian disimpan di `data/status-desain.json` dengan nilai `draf`, `menunggu oke`, atau `final`. Agent tidak boleh menyebut final sebelum user bilang oke. Varian yang sudah final tidak diubah bentuk, warna dasar, atau tata letaknya tanpa izin.

## Hasil Fase 1

Katalog dua kelompok sudah berdiri:

- `src/services/chart/gayaVarian.ts` berisi empat wajah desain.
- `src/services/chart/pembangunOpsi.ts` berisi 13 pembangun kanvas dan 6 pembangun HTML.
- `src/services/chart/chartDefault.ts` berisi 20 identitas chart dan fungsi `buildOpsi`.
- `src/services/chart/chartTemplate.ts` berisi matriks 45 sel terisi.
- `data/status-desain.json` mencatat status tiap sel, semuanya masih `draf`.
- `scripts/cek-matriks-chart.ts` mencetak sel bolong dan menyegarkan berkas status tanpa menurunkan status yang sudah ada.
- `tests/chartMatriks.test.ts` menjaga agar angka masuk sama dengan angka keluar dan tiap sel menghasilkan opsi.

Uji: `tsc` bersih, 219 tes lulus.

Varian yang belum ada tidak membuat kartu kosong. `buildOpsi` memakai varian lain dan mengembalikan `cadangan: true`.

## Berikutnya

Fase 2 membuat `WidgetChart.tsx` sebagai satu-satunya pemanggil `buildOpsi`, lalu Fase 3 memindahkan halaman Ringkasan ke matriks.

## Halaman Template Chart sekarang empat tab

Koreksi user: bukan dua tab, tetapi empat.

1. **Default Chart** — 31 tipe chart netral yang sudah ada, dengan rekomendasi pemakaian.
2. **Ringkasan**, **Analitik**, **Trafik** — satu tab per template, isinya hanya wajah chart milik template itu, lengkap dengan pratinjau dan badge status.

Angka wajah yang siap: Ringkasan 13, Analitik 11, Trafik 14. Identitas yang belum punya wajah ditulis terbuka di bawah tiap tab.

Komponennya `src/components/referensi/KatalogChart.tsx` dan `PratinjauChart.tsx`. Keduanya memanggil `buildOpsi`, tidak menyusun opsi sendiri.
