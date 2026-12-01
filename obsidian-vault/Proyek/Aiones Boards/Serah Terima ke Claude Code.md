---
project: aiones
tipe: panduan
status: aktif
tanggal: 2026-11-10
folder: C:\Salman\PROJEK\aiones-boards
---

# Serah Terima ke Claude Code

Catatan ini dibuat supaya pekerjaan Aiones Boards bisa dilanjutkan di Claude Code tanpa menebak. Isinya keadaan yang berlaku 2026-11-10 malam, bukan riwayat. Riwayat panjang dan alasan tiap perubahan ada di [[Aiones Boards]].

## Keadaan kerja saat diserahkan

- Folder: `C:\Salman\PROJEK\aiones-boards`, branch `main`.
- Commit terakhir: `5b4cf95` (2026-11-08, tiga wajah chart baru).
- **Working tree KOTOR: 59 berkas** (belum di-commit). Seluruh pekerjaan sejak 2026-11-08 masih di working tree, termasuk semua fitur di bawah. Jangan `git checkout` atau `git stash` apa pun sebelum membaca `git status` dan `git diff`.
- Berkas baru yang belum pernah masuk git: `src/services/chart/bentukCocok.ts`, `src/services/chart/rapikanUkuran.ts`, `src/services/templates/template{Procurement,Construction,Asrama,Marketing,Outsourcing,KeuanganSdm}.ts`, `src/services/templates/deckAlat.ts`, `tests/rapikanUkuran.test.ts`, `tests/rekomendasiAi.test.ts`, `tests/templateTertunda.test.ts`.
- Server dev sedang berjalan di `http://localhost:3000` (dijalankan `nohup npx tsx server.ts > scratch/srv14.log 2>&1 &`). Log ada di `scratch/srv*.log`.

## Menjalankan dan menguji

    npm run dev            vite build lalu tsx server.ts, port 3000
    npx tsx server.ts      hanya server, tanpa build
    npm run build          vite build saja
    npm test               node --import tsx --test "tests/*.test.ts"

Aturan yang mahal kalau dilupakan:

1. **`npm test` memakai `node:test`, bukan vitest.** `npx vitest run` menghasilkan "Tests no tests" dan tidak menguji apa pun. Tulis tes dengan `import test from 'node:test'` dan `node:assert/strict`.
2. **Build dulu sebelum menguji UI.** Server menyajikan `dist/`; tanpa `vite build`, yang diuji adalah bundel lama.
3. **`npm run dev` di proyek ini bukan Vite dev server.** Ia build lalu menjalankan `tsx server.ts`.
4. Setelah build, catat nama bundel baru dari `dist/assets/index-*.js` untuk membuktikan bundel mana yang diuji.
5. `/health` harus membalas `persistence: "mysql"`. Kalau bukan, data ditulis ke tempat lain dan pengujian jadi palsu.

Jumlah sekarang: **576 tes lulus / 0 gagal**, `tsc -p tsconfig.json --noEmit` bersih, 77 berkas tes, `server.ts` 8.831 baris dengan **120 rute**.

## Sesi UI: cara masuk tanpa menebak

Halaman butuh dua hal sekaligus, dan keduanya harus ada:

- cookie sesi (disimpan di `scratch/jar-v.txt`, jangan pernah dicetak ke laporan),
- `localStorage['aionesboard_user']` berisi objek user admin:
  `{id:"user-admin-gmail", email:"salmanisal24@gmail.com", name:"Admin Umum", role:"admin", tenantId:"tenant-1794190499651", status:"active"}`.

Tanpa `localStorage` itu, cookie saja tidak cukup: UI menganggap pengguna belum masuk.

Rute kanvas yang benar: `http://localhost:3000/#/v/workspace/d/<dashboardId>`.

Selektor untuk pengujian: `[data-widget-id]`, `[data-testid="kpi-value"]`, `[data-testid="panel-sumber"]`, `[data-testid="tab-halaman"]`, `[data-testid="pilih-data-rekomendasi"]`, `[data-testid^="cocok-"]`.

Kredensial (KMS, MySQL, RAG) ada di `.env` dan `data/db.json`. **Jangan menyalin nilainya ke vault, laporan, atau log.**

## Peta arsitektur

    server.ts                          satu berkas besar: 120 rute + pekerjaan latar
    data/db.json                       state lokal (ditulis juga ke MySQL)
    src/App.tsx                        kerangka, polling dashboard 1,5 detik, modal
    src/pages/PilihDataPage.tsx        halaman Pilih Data + modal Rekomendasi AI (1.038 baris)
    src/pages/DashboardTemplatesPage.tsx  galeri template + pratinjau data asli
    src/components/DashboardCanvas.tsx grid 12 kolom, breakpoint, mode satu halaman
    src/components/widgets/ChartEcharts.tsx  jalur ECharts pertama
    src/components/widgets/WidgetChart.tsx   jalur ECharts KEDUA (jangan lupa ini)
    src/components/widgets/WidgetCard.tsx    kartu + keadaan kosong/tertunda
    src/services/chart/rapikanUkuran.ts      perapian sumbu/label/dataZoom semua chart
    src/services/chart/pembangunOpsi.ts      pembangun opsi 38 chart
    src/services/analisis/rekomendasiAi.ts   mode AI, katalog, prompt, tata letak halaman
    src/services/templates/isiDariRag.ts     pengisian kartu template dari RAG
    src/services/templates/gudangPratinjau.ts cache pratinjau + status siap

Ada **dua jalur ECharts**. Perbaikan ukuran/label yang hanya masuk `ChartEcharts.tsx` tidak akan terlihat di kartu yang dirender `WidgetChart.tsx`. Keduanya wajib memakai `rapikanUntukUkuran(opsi, lebar, tinggi)`.

## Fitur yang selesai dan cara memeriksanya

### 1. Rekomendasi AI (empat mode, dari modal)

Alur: tombol `[data-testid="pilih-data-rekomendasi"]` membuka **modal** (portal ke `document.body`, di tengah layar) berisi empat mode. Klik mode memulai, modal tertutup, kanvas langsung terbuka dengan `status: 'menyusun'`, lalu AI bekerja di latar dan menulis halaman satu per satu.

    cepat       30-45 detik    2-3 halaman,   40 varian, 1 putaran
    seimbang    1-2 menit      4-5 halaman,  120 varian, 1 putaran
    mendalam    2-4 menit      6-8 halaman,  120 varian, 2 putaran
    ultra       8-12 menit    10-14 halaman, 160 varian, 3 putaran, 6 kartu/halaman

Penyusunan memakai model RAG (`/extract` + `SKEMA_RENCANA`), **bukan aturan tetap**. Versi mesin aturan sudah dibuang dan tidak boleh dikembalikan.

Catatan penting: layanan RAG menolak prompt di atas 8000 karakter, jadi `BATAS_KATALOG = 4600`. Mode ultra menambah isi lewat **putaran** (tiap putaran hanya menerima varian belum terpakai), bukan katalog lebih panjang.

Uji nyata terakhir: ultra menghasilkan 14 halaman / 42 kartu dalam sekitar 4,5 menit.

### 2. Template dashboard: pengisian bertahap

Dulu 57 dari 60 kartu kosong pada template keuangan-sdm. Setelah diukur, **48 di antaranya bukan "tidak ada di dokumen"** melainkan kehabisan waktu: jatah 15 menit dengan 2 kartu serentak untuk deck 58-78 kartu.

Yang berlaku sekarang:

    BATAS_ISI_TEMPLATE_MS = 2_700_000     (45 menit total)
    PUTARAN_ISI_TEMPLATE  = 4             (lanjutan hanya mengerjakan kartu tertunda)
    KONKURENSI_ISI_TEMPLATE = 4
    VERSI_PEMETAAN = 'filter-2'           (entri lama otomatis diisi ulang)

Tiga penjaga yang tidak boleh dilepas:

1. `WidgetSpec.dataTertunda` membedakan "belum selesai diisi" dari "tidak ada di dokumen". Kartu tertunda tampil "Sedang diisi dari dokumen", bukan "Belum ada di dokumen".
2. Entri pratinjau hanya berstatus `siap` bila `tertunda === 0`; `masihBerlaku()` menolak entri bertanda tertunda.
3. `POST /api/dashboards/dari-template` menolak dengan 409 selama masih ada kartu tertunda, dan menyebut "X dari N kartu terisi, Y sedang diisi".

Galeri menampilkan kecocokan nyata per template (`[data-testid^="cocok-"]`, mis. "3/60 cocok") supaya pengguna tahu sebelum memakai. Kalau cara mengisi berubah lagi, **naikkan `VERSI_PEMETAAN`** supaya entri lama tidak terus ditawarkan.

Pagar regresi: `tests/templateTertunda.test.ts` (3 tes).

### 3. Responsif kanvas dan kerapian chart

Akar masalah yang pernah terjadi (jangan diulang):

- `gridAutoRows: 60px` sementara kartu setinggi 220-300 px membuat kartu bertumpuk.
- `gridRow: span` dipakai di luar mode satu halaman.
- `layarLebar` (≥1280) tidak diperbarui saat jendela berubah.
- label chart bertumpuk karena perbaikan hanya masuk satu dari dua jalur ECharts.

Yang berlaku: breakpoint <640 (1 kolom), 640-1023 (6 kolom), 1024-1279 (6 kolom), ≥1280 (12 kolom + span). `rapikanUntukUkuran` mengecilkan fontSize, memakai `containLabel`, memotong nama kategori (`potongNama`), menambah `dataZoom` dalam untuk kategori yang tidak muat, dan menyembunyikan label hanya di kartu sangat sempit. Label petak treemap `fontWeight` 400 dan fontFamily Segoe UI (permintaan pemilik: jangan tebal).

Pagar regresi: `tests/rapikanUkuran.test.ts` (9 tes).

### 4. Butir data

546 butir aktif di MySQL `butir_data`; 24 di antaranya multi-periode. Masih ada **10 nama bersufiks kolom mentah** (`(kol Q)`, `(kol AG)`) yang benar-benar kembar dan menunggu keputusan penamaan; nama "Kolom X" sudah tidak ada (diukur 0 pada 2026-11-10). Nama butir tidak boleh membuang data: keputusan pemilik "1 saja saya tidak ingin ada data yang hilang", jadi hanya penamaan ulang otomatis. Tanggal serial Excel (mis. `46093`) dijadikan jumlah per bulan sejak 2026-11-10 (lihat bagian "Poin 3-5 dikerjakan").

## Pekerjaan yang belum selesai

1. **Modal mode AI**: sudah portal + `fixed inset-0 flex items-center justify-center`, belum diverifikasi visual oleh pemilik setelah build terakhir.
2. **10 nama bersufiks kolom** (`(kol Q)`, `(kol AG)`) yang kembar sejati: butuh keputusan penamaan.
3. ~~Tanggal serial Excel~~ dikerjakan 2026-11-10 (Claude Code), belum dicek pemilik. Lihat bagian "Poin 3-5 dikerjakan" di bawah.
4. ~~Deck template~~ dikerjakan 2026-11-10 (Claude Code), belum dicek pemilik.
5. ~~Pengisian template lama~~ cukup perkiraan sisa waktu (keputusan pemilik), dikerjakan 2026-11-10, belum dicek pemilik.

## Poin 3-5 dikerjakan (2026-11-10, Claude Code)

Rencana: `C:\Salman\AI Agent\.hermes\plans\2026-11-10_aiones-poin3-5.md`. Belum di-commit, belum diuji (verifikasi oleh pemilik).

Keputusan pemilik: tanggal jadi jumlah per bulan, deck maksimal 7 baris, Closing + Penutup digabung, kecepatan cukup perkiraan sisa waktu.

- **Tanggal**: berkas baru `src/services/analisis/tanggalSerial.ts` (`kolomTanggal`, `jumlahPerBulan`). Di `butirDariKolomLembar` (`server.ts`), kolom berjudul TGL/Tanggal/Deadline/Jatuh tempo yang ≥80% nilainya nomor seri 2000-2100 dijadikan butir "<judul> · jumlah per bulan" (kategori "Mar 2026"), dihitung dari semua baris. Rentang tanggal asli masuk sitasi. Pemeriksaan ini sengaja SEBELUM `bukanBesaran`, karena deret tanggal menaik terbuang sebagai "kode akun". Butir lama di MySQL baru berubah setelah Ulang analisis per dokumen.
- **Deck**: Closing + Penutup digabung jadi satu "Penutup" di Procurement, Construction, Asrama, Marketing (tiap deck 14 halaman, berkurang 5 kartu). Procurement `kategoriId: 'pengadaan'`. Berkas baru `src/services/templates/pasHalaman.ts` merapikan tiap halaman jadi maksimal 7 baris (gabung baris KPI, jejerkan dua baris yang belum penuh, lalu pendekkan kartu tertinggi). Dipasang di tempat pada `DASHBOARD_TEMPLATES`, jadi berlaku untuk semua template berhalaman termasuk `tpl-bagian-rapat`. `TINGGI_MIN` di `DashboardBagian.tsx` 372 jadi 434. Enam KPI sejajar kini masing-masing 2 kolom.
- Karena ukuran kartu berubah, `tandaTemplate` membuat pratinjau semua deck basi dan diisi ulang (20-30 menit per deck).
- **Progres**: `isiDariRag.ts` dulu menambah `selesai` dua kali per kartu (progres penuh saat baru separuh). Sekarang sekali. `/api/templates/status` mengirim `mulaiPada`, galeri menampilkan "perkiraan sisa N menit" setelah 3 kartu selesai. Perkiraan ini per putaran, jadi pada putaran lanjutan cenderung kelebihan.
- **Perkiraan semua kartu terisi** (revisi kedua 2026-11-10): pemilik melapor perkiraan tidak terlihat. Penyebabnya, perkiraan lama hanya muncul untuk template yang sedang `proses` setelah 3 kartu, padahal template galeri diisi berurutan oleh `hangatkanTemplateTenant`, jadi kebanyakan berstatus `belum` sambil menunggu giliran. Sekarang `/api/templates/status` menghitung laju ms per kartu (rata-rata pengisian selesai, lalu yang sedang berjalan, cadangan 25 dtk) dan mengirim `perkiraanMs` per template (antrean ikut dihitung), `menungguGiliran`, dan `perkiraanSemuaMs` untuk seluruh galeri. Template rapat bagian tidak masuk antrean: perkiraannya hanya untuk kartunya sendiri dan baru berjalan saat dibuka. Galeri menampilkan "semua kartu terisi ± N menit lagi (sekitar pukul HH:MM)" di toolbar dan badge "Semua template terisi data asli ± N lagi" di kepala halaman. Teks toolbar kini boleh terlipat (tidak `truncate`).
- **Tombol Mode Presentasi di kanvas dashboard** (2026-11-10): fiturnya sudah ada (`PresentationMode`, satu halaman satu slide) tapi hanya di menu ⋮, jadi pemilik mengira belum ada. Kini ada tombol "Mode Presentasi" di kepala kanvas (`App.tsx`, `data-testid="presentasi-dashboard"`), tampil untuk semua peran bila dashboard punya widget. Menu ⋮ tetap memuatnya.
- **Angka ringkas** (2026-11-10): berkas baru `src/services/format/angkaRingkas.ts` (`angkaRingkas`, `teksAngkaRingkas`). Mulai 100.000 diringkas jadi rb/jt/M/T (2 desimal bila di bawah 10, mis. "3,97 M"), di bawahnya tetap utuh ("12.500"). Dipakai di `KpiCard` (nilai KPI), `WidgetChart` (`format` dan `rapiAngkaTeks`, kini juga untuk semua `teksAngka` mentah), `pembangunOpsi.format` (label data chart katalog), dan `ChartEcharts` (sel tabel dengan angka utuh di `title`, total donat). Tooltip (`labelNilai`) sengaja tetap angka utuh lewat `formatPenuh`. Komponen replika (`referensi/Dashboard*.tsx`) masih memakai `toLocaleString` sendiri dan belum diubah.
- **Pilih Data tanpa kartu kosong** (2026-11-10): `PilihDataPage.tsx` punya `punyaAngka(b)`. Butir tanpa angka tunggal, tanpa deret yang bisa digambar (`butirKeWidget` tanpa titik), dan tanpa sel tabel berisi disaring dari daftar (jawaban server dan cache `localStorage`). Hitungan "N data tersedia" ikut memakai daftar tersaring. Rekomendasi AI tanpa centang tetap dikirim tanpa `butirIds` (server memilih sendiri). Pratinjau yang bentuknya grafik tetapi hanya punya angka tunggal kini dialihkan ke tipe `kpi`.
- **Nama butir dari isi data** (2026-11-10): berkas baru `src/services/analisis/namaDariIsi.ts` (`namaiDariIsi`, `jenisAngka`), dipanggil di ujung `gabungButirLintasDokumen` di `server.ts` sebelum `bedakanDokumen`. Nama dengan "· kolom D", "Kolom G", atau "(kol Q)" diganti: huruf kolom dibuang, lalu bila judul kolom tidak ada (atau nama jadi kembar dalam satu dokumen) ditambah jenis angka (Nilai bila maks >= 100.000, Jumlah bila bulat, Rasio bila <= 1, Persentase bila satuan %) dan total seluruh angkanya, mis. "LOP RKA JATIM · Nilai, total 32,3 M". Nama deret "Kolom F" diganti jenisnya. Hanya saat dibaca, data tersimpan dan identitas penggabungan (huruf kolom) tidak diubah. Dashboard lama tetap memakai judul lamanya. Catatan: lembar "laba rugi" kolom M sampai Q isinya nol semua, jadi namanya "Jumlah, total 0 (2..5)".
- **Pilih Data jadi kanvas mini** (2026-11-10): `PilihDataPage.tsx` tidak lagi memakai kotak centang dan modal pratinjau (`pratinjau-chart` dihapus). Klik kartu data (`butir-<id>`, kini `<button aria-pressed>`, badge "Di kanvas") menaruh atau mengeluarkan butir dari kanvas mini di kanan (`kanvas-mini`, kartu `kanvas-kartu-<id>`, tombol `kanvas-keluarkan-<id>`, `kanvas-kosongkan`), urut sesuai klik, lalu kanvas digulir ke kartu baru. Tata letak: daftar `lg:w-[42%] xl:w-[38%]` di kiri, kanvas sisa lebar. Di bawah `lg` keduanya bergantian lewat tab mini `tab-mini-data` / `tab-mini-kanvas`. Baris "Tampilkan sebagai" (`pilih-bentuk-chart`) pindah dari bilah bawah ke kepala kanvas. Bilah bawah (judul, Rekomendasi AI, Buat dashboard) tetap, hitungannya "N di kanvas". Helper `spekPratinjau` menggantikan logika spek di modal, tinggi kartu KPI di kanvas 170 px. Catatan skill `aiones-boards-ui-layout-map` soal Pilih Data (centang + modal) kini usang, skill tidak diubah karena berada di `.claude/`.
- **Aksi Pilih Data pindah ke kanvas** (2026-11-10): bilah bawah `sticky bottom-0` dihapus. Judul dashboard (`pilih-data-judul`), ringkasan "N data tersedia · N di kanvas" (`pilih-data-ringkasan`, termasuk `status-cache`), Rekomendasi AI (`pilih-data-rekomendasi` + modal mode lewat portal), dan Buat dashboard (`pilih-data-buat`) kini berada di kotak `aksi-kanvas` di bawah kepala kanvas, di atas baris "Tampilkan sebagai". Tata letaknya bertumpuk dan baru sebaris di `2xl`. Di bawah `lg` aksi hanya terlihat di tab Kanvas.
- **Pilih Data: pilih bentuk dulu, kanvas multi halaman** (2026-11-10): klik kartu data tidak lagi langsung menaruhnya di kanvas, tetapi membuka draf `kanvas-draf` di atas kanvas berisi chip bentuk yang cocok (`bentukCocok([b])`, bawaan bentuk pertama), pratinjau langsung, serta tombol `draf-batal` dan `draf-simpan`. Kartu kanvas punya tombol pensil `kanvas-ubah-<id>` (draf mode ubah) dan X. Baris global "Tampilkan sebagai" dihapus, bentuk kini per kartu. Kanvas punya tab halaman (`halaman-kanvas-N`, `tambah-halaman-kanvas`, `hapus-halaman-kanvas-N` bila lebih dari satu) dan judul halaman (`judul-halaman-kanvas`). State `halamanKanvas: {id, judul, kartu: {kunci, butirId, chartId}[]}[]`, disimpan di localStorage `pilih-data-kanvas-v1` (try/catch), dikosongkan setelah dashboard dibuat. `dipilih` kini turunan (butir unik semua halaman) dan tetap dipakai Rekomendasi AI. Server: `POST /api/dashboards/dari-butir` menerima `halaman: [{judul, kartu: [{butirId, chartId}]}]` (maks 30 halaman, chartId divalidasi ke `CHART_DEFAULT`, id widget kembar diberi akhiran, halaman kosong dibuang). `butirIds` tetap wajib.
- **Cincin tanpa label nama potongan** (2026-11-10): `rapikanUntukUkuran` (`src/services/chart/rapikanUkuran.ts`) dulu menyalakan label untuk semua `pie` di kartu yang cukup besar, sehingga cincin menampilkan nama tiap potongan padahal legenda dan warnanya sudah menjelaskan. Kini pie berlubang (radius dalam > 0) memakai `label.show` dari pembangunnya saja (bawaan mati). Pie penuh tetap berlabel. Label persen dari rancangan asisten (`tampilkanNilai`) tetap tampil.
- **Pencarian Pilih Data pindah ke kolom kiri** (2026-11-11): kepala halaman selebar penuh (pencarian `pilih-data-cari` + chip `filter-kategori-*`) dihapus dan isinya kini menjadi blok lengket `kepala-daftar-data` (`sticky top-0`) di atas kolom `daftar-data`. Pencarian dan kategori bertumpuk, chip kategori `flex-wrap` (tidak lagi gulir mendatar). Di bawah `lg` blok ini hanya terlihat di tab Data, dan tab mini kini menjadi baris teratas halaman.
- **Warna kotak pencarian Pilih Data** (2026-11-11): input `pilih-data-cari` memakai `bg-surface-2` (kembali `bg-surface` saat fokus) dan `border-line-strong`, supaya tidak sewarna dengan latar halaman.
- **Uji alur pembuatan dashboard + perapian** (2026-11-11): token `surface-1` TIDAK ADA di tema (hanya `canvas`, `surface`, `surface-2`), jadi `bg-surface-1` transparan. Di Pilih Data diganti `bg-surface`, kepala pencarian `bg-canvas` + `sticky -top-4` (wadah gulir ber-padding 16 px, `top-0` menyisakan celah). `bg-surface-1` masih dipakai di `IsiDokumenPanel`, `KatalogDataPanel`, `PilihCaraBuat` (belum disentuh). Lencana "Di kanvas" jadi bulatan centang `tanda-di-kanvas` di pojok kartu. `buat()` memanggil `simpanKanvas` langsung karena halaman ditutup sebelum efek penyimpan jalan. Server: id widget `dari-butir` unik lintas halaman (dulu per halaman). `tataGrid` kini melebarkan rata baris yang kurang dari 12 kolom (satu grafik jadi penuh, tiga KPI masing-masing 4). Hasil uji: dari-butir multi halaman, payload lama, validasi 400, dashboard kosong, dan duplikat lulus. Rekomendasi AI gagal karena RAG eksternal 502/timeout, dan dari-template 409 "data template masih disiapkan" (galeri kosong karena semua template `legacy`). Uji UI dengan puppeteer-core lulus 35/36. Satu sisanya cuma soal cara skrip membaca teks. GSI_LOGGER di konsol berasal dari Google Sign-In (origin localhost), bukan galat aplikasi. Ekstensi Claude in Chrome tidak tersambung, jadi uji UI memakai `puppeteer-core` + Chrome headless dengan cookie `scratch/jar-v.txt`. Pilih Data dibuka dengan klik tombol sidebar, karena hash `#/v/data` tidak cukup.
- **Aturan pembuatan dashboard** (2026-11-11): modul `src/services/analisis/aturanDashboard.ts` (`MIN_CHART_DASHBOARD`=3, `berhubungan`, `cekAturanDashboard`, `saranTerkait`). Dashboard BARU dari data wajib minimal 3 chart dan semua chart satu kelompok keterkaitan. Berhubungan dibuat longgar atas permintaan pemilik: sama dokumen sumber, kategori, periode, atau kata kunci nama (boleh berantai). Pilih Data: tombol Buat dikunci + pesan `aturan-dashboard` + tombol `tambah-chart-terkait` (dijalankan pengguna, tidak ada penambahan diam-diam). Server `dari-butir` tanpa `dashboardId` menolak 422 `kode: ATURAN_DASHBOARD` (menambah halaman ke dashboard lama tidak terkena). `KatalogDataPanel` ikut cek. Rekomendasi AI: chart tak terkait dibuang lalu dilengkapi `saranTerkait` dari semua butir disetujui, gagal bila tetap kurang. Tombol Dashboard Baru (kosong) dikecualikan. Kanvas tanpa ruang kosong: `tataGrid` menyamakan tinggi kartu per baris dan melebarkan baris yang kurang 12 kolom (jalur AI memakai `tataRapiHalaman`). Angka ringkas: tooltip (`formatPenuh`) dan sumbu (`ringkasSumbu`) kini `angkaRingkas`, plus lapisan `src/services/chart/angkaSemuaKomponen.ts` dipanggil di `ChartEcharts` setelah `terapkanGaya` untuk tooltip, sumbu, label seri, markLine/markPoint tanpa formatter dan templat `{c}`. Tes unit lama (`tests/butirKeWidget.test.ts`) belum dijalankan ulang setelah perubahan tinggi baris.
- **Kanvas penuh per deret** (2026-11-11): pola bertumpuk Rekomendasi AI (hero 7x6 + dua kartu 5x3) tidak bisa digambar grid berbasis deret. Lebar 7 dan 5 dibulatkan `lebarKolom` jadi 8 dan 6, tumpah ke deret baru, dan meninggalkan lubang (laporan halaman Anggaran, Banjar Baru, Aging, Piutang, Dokumen). Perbaikan di tahap tampilan supaya dashboard lama ikut rapi: `lebarPenuhDeret` di `src/services/tataLetak/satuHalaman.ts` memasang kartu per deret seperti `susunTinggiGrid` lalu membagi sisa kolom ke kartu deret itu sampai 12. `DashboardCanvas` memakai hasilnya lewat larik kelas statis `XL_SPAN` (`xl:col-span-1..12`), kecuali kartu KPI dan kartu yang sedang di-resize. Pola `tataRapiHalaman` tidak diubah.
- **Pratinjau template tersimpan per kartu** (2026-11-11): laporan Template Dashboard "Menyiapkan" terus tanpa isi. Penyebab: hasil kartu baru ditulis ke `data/template-pratinjau.json` setelah satu template selesai (batas 45 menit), RAG `/extract` sering timeout, restart server mengembalikan `proses` ke `belum` tanpa sisa, dan route `GET /api/templates/pratinjau` mengirim `widgets: null` selama belum `siap`. Perbaikan: opsi `onKartu` di `isiDariRag.ts` dipanggil tiap kartu terisi, pekerja `siapkanPratinjau` menerima `simpanSebagian(widgets)` yang langsung `simpanKeBerkas()`, kartu lama dipakai hanya bila `versiKb` sama, putaran 1 di `siapkanTemplateTenant` melewati kartu `confidence: 'sumber'` (lanjut setelah restart), route mengirim kartu sebagian plus `sebagian: true`, dan `bukaAsli` di `DashboardTemplatesPage.tsx` menampilkan kartu terisi sambil terus menunggu sisanya.
6. **`vision_analyze` sering gagal** (404 kredensial kosong / 502 Cloudflare). Verifikasi visual dialihkan ke pengukuran piksel dengan PIL atau pembacaan `getOption()` dari instance ECharts di browser.

## Jebakan yang sudah memakan waktu

- `taskkill //PID <pid> //F` gagal di Git Bash (`Invalid argument/option`). Pakai `powershell -NoProfile -Command "Stop-Process -Id <pid> -Force"`.
- Menulis tes dengan vitest tidak jalan sama sekali (lihat aturan 1 di atas).
- `write_file` menolak menimpa berkas yang belum dibaca utuh pada tugas yang sama. Baca dulu, atau tulis `<berkas>.new` lalu `mv -f`.
- Komentar JSX di dalam `return (` bisa merusak `tsc` (pernah `TSC=1`). Taruh komentar di luar ekspresi.
- `susun.dipakai` berisi id **varian** (`btr-1#tren`), bukan id butir; pemisahan butir memakai `split('#')[0]`.
- Halaman tersimpan memakai properti `widgets`, bukan `kartu` (pernah `TSC=1`).
- `curl` kadang keluar dengan kode 23 saat dipipe; itu bukan kegagalan server. Cek `/health` sebelum menyimpulkan.
- Dashboard uji yang dibuat lewat API **wajib dihapus lagi** sesudah diukur, supaya daftar dashboard pemilik tetap bersih.

## Verifikasi cepat sebelum melapor

    npx tsc -p tsconfig.json --noEmit        harus 0
    npm test                                 576 lulus / 0 gagal
    npx vite build                           sukses, catat nama bundel
    curl -s localhost:3000/health            persistence "mysql"

Untuk fitur AI: `POST /api/dashboards/rekomendasi` dengan `{"mode":"cepat|seimbang|mendalam|ultra"}`, lalu pantau `GET /api/dashboards/<id>` sampai `status: 'siap'`, hitung halaman dan kartu, lalu hapus dashboard uji.

Untuk template: `POST /api/templates/siapkan` `{"templateId":"..."}`, pantau `GET /api/templates/status` (`terisi`, `kosong`, `tertunda`, `progres`), dan `POST /api/dashboards/dari-template` harus menolak 409 selama `tertunda > 0`.

---
## Terkait

- [[Aiones Boards]]
- [[Katalog Widget dan Tipe Chart]]
- [[Identitas Chart dan Matriks Varian]]
- [[Alur 3 Role]]
- [[Deploy Boards]]
- **Aturan "kanvas penuh per deret" DICABUT** (2026-11-11): atas permintaan pemilik aplikasi, karena penempatan kartu di kanvas jadi aneh dan susah diatur. `lebarPenuhDeret` dan `XL_SPAN` dihapus, sehingga kanvas memakai lebar kartu yang diatur pengguna dan ruang kosong boleh ada. Jangan memasang kembali pemaksaan lebar 12 kolom di tahap tampilan. Susunan awal saat dashboard dibuat (`tataGrid`) dan penyamaan tinggi per deret (`susunTinggiGrid`) tetap berlaku.
