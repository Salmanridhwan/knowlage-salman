# Revisi Bahasa Modul (calque terjemahan & titik koma)

Pakai saat user melapor "penggunaan bahasanya kurang kalau di Bahasa Indonesia" atau saat menyisir
frasa aneh dan titik koma di naskah modul PABW.

## Gejala utama: calque dari bahasa Inggris

Naskah disusun dengan pola kalimat Inggris lalu diterjemahkan harfiah. Pola yang terbukti di Modul 05
dan perbaikannya (kiri = lama, kanan = disetujui user 2026-10-25):

| Lama | Perbaikan |
|---|---|
| titik tolak proyek | kondisi proyek di akhir Modul N |
| sudah memiliki pengelolaan data lengkap | sudah dapat mengelola data |
| hasil relasi banyak ke banyak | yang dihubungkan oleh relasi banyak ke banyak |
| Yang belum ada justru bagian yang paling depan dilihat pengguna | Yang justru belum tersedia adalah bagian yang pertama kali dilihat pengguna |
| halaman sambutan setelah masuk | halaman utama setelah masuk |
| migrasi masih berstatus berjalan | migrasi sudah dijalankan (berstatus Ran) |
| menunjukkan gelombang penjalanan | menunjukkan kelompok penjalanan migrasi |
| berkas yang akan disentuh / menyentuh beberapa direktori | berkas yang akan diubah / mencakup beberapa direktori |
| hanya memindahkan jalan pintas | hanya menyembunyikan tautannya |
| bilah navigasi yang sadar status login | bilah navigasi yang menyesuaikan status login |
| Dua pintu masuk ke dalam sistem | Dua jalur masuk ke dalam sistem |
| seluruh pekerjaan berat didelegasikan | seluruh proses verifikasi kredensial didelegasikan |
| tidak dibawa ke mana-mana ketika ditolak | tetap berada di halaman yang sama ketika ditolak |
| diimplementasikan setengah hati | dikerjakan tidak tuntas |
| aset Tailwind hilang | aset Tailwind tidak tersedia |
| Dampaknya pada proyek ini nyata | Dampaknya pada proyek ini terlihat langsung |
| Gejala yang muncul membingungkan karena X | Gejala yang muncul membingungkan: X |

Empat pola penyebabnya:

1. Kata kerja manusia dipasang pada benda (berkas "menyentuh" direktori, aset "hilang").
2. Istilah Inggris diterjemahkan kata per kata (starting point, entry point, auth-aware, half-heartedly).
3. Klausa majemuk disambung titik koma seperti di Inggris.
4. Kalimat majemuk panjang yang di Inggris enak dibaca, di Indonesia jadi berliku.

Judul juga termasuk: judul kiasan ("Titik tolak proyek", "Dua pintu masuk") diganti sebutan lugas,
dan kalimat pengantar yang menyebut judul lama ikut disesuaikan (mis. "bagian 1.4.1 memeriksa
kondisi proyek dari Modul 4").

Judul anak sub-bab yang hanya berisi dua kata benda juga tidak menjelaskan isi, dan user
menandainya sebagai bahasa yang kurang masuk. Tambahkan kata yang menerangkan (pengertian,
penamaan, pengelompokan, struktur, aturan, cara). Perbaikan Modul 06 (disetujui 2026-10-31):

| Lama | Perbaikan |
|---|---|
| c. Sumber daya dan URI | c. Sumber daya dan penamaan URI |
| a. API dan Web API | a. Pengertian API dan Web API |
| e. Kode status HTTP | e. Kode status HTTP dan pengelompokannya |
| f. Format JSON | f. Struktur dan aturan penulisan JSON |

Saat judul ini diganti, paragraf pertama di bawahnya ikut diberi penjelasan istilah. Contoh pada
Modul 06: singkatan URI ditulis lengkap (Uniform Resource Identifier) dan diterangkan sebagai
alamat pengenal sumber daya di dalam API, bukan dibiarkan sebagai akronim tanpa keterangan.

## Temuan Modul 06 (disetujui user 2026-10-31)

Modul 06 ditulis dengan struktur Modul 05 sehingga calque lama ikut terbawa. Pasangan yang
sudah diperbaiki dan wajib dipakai pada modul berikutnya:

| Lama | Perbaikan |
|---|---|
| Titik tolak proyek (juga rujukan "bagian 1.4.1 memeriksa titik tolak proyek") | Kondisi proyek di akhir Modul 5 (angka modul menyesuaikan) |
| Kedudukan controller pada API | Peran controller pada API |
| Fase baca / Fase tambah data | Tahap baca / Tahap tambah data |
| batas penyarangan, penyarangan sumber daya | sumber daya bersarang |
| berkembang sendiri-sendiri | dikembangkan secara terpisah |
| satu potong kode | satu bagian kode |
| kesalahan baca | kesalahan pembacaan |
| dilempar sebagai pengecualian oleh Laravel | Laravel melempar ... sebagai pengecualian |
| Pemanggil tidak perlu mengetahui isi internal pemanggil yang lain | Pihak yang memanggil tidak perlu mengetahui isi internal pihak yang dipanggil |
| server hanya menerima data jadi | server hanya menerima data yang sudah tersusun |
| Yang perlu dipegang, ... | Yang perlu diingat, ... |
| Harga yang dibayar adalah ... | Konsekuensinya, ... perlu ... |
| pengecualian yang berujung pada kode 404 | pengecualian yang menghasilkan kode 404 |
| Bagian yang perlu diperhatikan, ... | Yang perlu diperhatikan, ... |
| Akibatnya pada klien perlu dinyatakan jelas | Akibat pada klien perlu dinyatakan dengan jelas |
| Materi umum menyatakan ... / Klaim itu diuji ulang | Banyak panduan menyatakan ... / Pernyataan itu diuji |
| address bar | kolom alamat |
| Poin keenam belum ditutup oleh modul ini | Poin keenam belum diselesaikan modul ini |
| siapa pun yang dapat menjangkau server | siapa pun yang dapat mengakses server |

Dua catatan dari Modul 06. Pertama, kalimat "Materi umum ..." adalah jejak penyusunan dan tidak
boleh muncul di naskah mahasiswa. Kedua, satu kalimat yang menuat "serta tidak ada nilai boolean
maupun null karena" harus pecah menjadi dua kalimat, karena pola "serta tidak ada ... karena ..."
tidak nyambung dalam bahasa Indonesia.

## Kata yang tidak dipakai di naskah

| Jangan | Pakai |
|---|---|
| galat, penanganan galat, galat validasi | kesalahan, penanganan kesalahan, kesalahan validasi |
| galat terpusat | penanganan kesalahan di satu tempat |
| — (em dash) di prosa | koma, titik, atau kata sambung |

Alasan: "galat" adalah padanan resmi error tetapi tidak dipahami pembaca. User menandainya langsung
pada Modul 06 ("ini juga galat apaan, gunakan bahasa yang mudah dipahami saja"). Seluruh 17
kemunculan diganti, termasuk judul anak sub-bab dan label Tugas.

Istilah Inggris yang terpaksa dipakai diberi keterangan sekali di tempat pertama. Contoh yang sudah
disetujui: pengecualian (exception), closure (fungsi tanpa nama). Istilah teknis yang sudah lazim di
mata kuliah (endpoint, response, middleware, controller, migration) dibiarkan apa adanya.

## Catatan produksi yang tidak boleh masuk naskah

Paragraf yang mengaku proses penyusunan ("seluruh tangkapan layar pada modul ini diambil setelah
modul selesai dikerjakan") dibuang. Sisakan bagian yang berguna bagi mahasiswa, misalnya
"Beberapa gambar pada modul ini memperlihatkan berkas dan kolom yang baru ditambahkan, misalnya
middleware `EnsureUserIsAdmin`, `DashboardController`, dan kolom is_admin."
Alasannya: gambar memang perlu peringatan karena menampilkan kolom is_admin sebelum kolom itu
dibuat pada langkah sebelumnya.

## Titik koma

Aturan user: prosa naskah tidak memakai titik koma. Cara menyisir:

1. Kumpulkan baris berisi `;` di luar pagar kode. Blok kode PHP/SQL penuh titik koma, jadi
   saringan pagar wajib.
2. Ganti `; X` menjadi `. X`, huruf pertama klausa baru dikapitalkan. Bila berada di dalam sel
   tabel, pakai koma.
3. Jangan sentuh `;` di dalam inline code (contoh: `require __DIR__.'/auth.php';`) maupun blok kode.
4. Bila satu kalimat memuat tiga klausa berderet ("tanpa A, ...; tanpa B, ...; tanpa C, ..."),
   pecah jadi tiga kalimat, jangan hanya menukar tanda.
5. Verifikasi: buang pagar kode DAN inline code, lalu `count(";")` harus 0.

Status 2026-10-25: Modul 05 = 0 titik koma di prosa. Status 2026-10-31: Modul 06 = 0 titik koma
di prosa dan sudah disisir calque (skrip `_tools/sisir-bahasa-m6.py`). Belum disisir: Modul 00
(3), 01 (7), 02 (53), 03 (12), 04 (11). Tiap modul yang disisir wajib build ulang docx + PDF
sendiri.

## Alur kerja revisi bahasa

1. Sunting **dua berkas**: `_sumber_v2/… (SUMBER v2).md` dan `praktikan/… (PRAKTIKAN).md`.
   Berkas praktikan sudah berbeda (placeholder gambar sudah jadi baris `![…]`), jadi menyunting
   sumber saja tidak berpengaruh ke PDF.
2. Bila user minta laporan dulu, laporkan temuan bernomor (lokasi + usul perbaikan) dan tunggu
   keputusan. Jangan perbaiki diam-diam.
3. Bangun ulang: `python _tools/regenerasi-docx.py "praktikan/<berkas>.md"` lalu
   `powershell -NoProfile -ExecutionPolicy Bypass -File _tools/ekspor-pdf-m5.ps1`.
4. Buktikan dari PDF, bukan dari `.md`: `pdftotext -layout <pdf> <berkas.txt>` (ke BERKAS, lihat
   pitfall), lalu hitung frasa lama (harus 0) dan frasa baru (harus > 0).
5. Periksa daftar bernomor tetap 1..N dan tidak ada paragraf terbelah.

## Pitfall

- **Substitusi regex `\s+` antar kata menelan baris kosong dan indentasi butir daftar.** Kasus
  nyata: penggantian `…dari sesi. (b)` pada Tugas Pendahuluan nomor 12 menyisakan baris kosong di
  tengah butir, sehingga butir itu pecah jadi dua paragraf. Sesudah substitusi, pindai
  `\n\n {3,}\S` di luar blok kode, atau ganti per kalimat dengan batas baris eksplisit.
- **`pdftotext ... -` (stdout) dipotong ±50 ribu karakter** oleh lapisan terminal, sedangkan modul
  50 halaman menghasilkan ±85 ribu. Akibatnya frasa di halaman belakang dilaporkan "tidak ada"
  padahal ada, dan sempat disimpulkan docx/PDF masih versi lama. Selalu tulis ke berkas.
- **Jangan menilai hasil dari `.md`.** Yang diserahkan ke user adalah PDF. Frasa baru yang hanya ada
  di `.md` berarti docx/PDF belum dibangun ulang.
- **Inline code tidak boleh ikut disisir.** Titik koma pada `require __DIR__.'/auth.php';` adalah
  sintaks PHP, bukan gaya penulisan.
- **Perbaiki judul sekaligus rujukannya.** Mengganti `a. Titik tolak proyek` menjadi
  `a. Kondisi proyek di akhir Modul 4` menuntut kalimat pengantar 1.4 yang menyebut "bagian 1.4.1
  memeriksa titik tolak proyek" ikut diubah, kalau tidak naskah menyebut judul yang sudah tidak ada.
- **Penggantian satu kalimat menyatukan baris terbungkus menjadi baris >200 karakter.** Pola
  `[ \n]+` antar kata memang membuat frasa panjang mudah diganti, tetapi hasilnya satu baris
  panjang. Sesudah batch penggantian, bungkus ulang baris >90 karakter di luar pagar kode dengan
  indentasi awal yang sama (`textwrap.wrap(..., width=79)`), lalu pastikan tidak ada butir daftar
  yang lanjutannya jatuh ke kolom 0. Tanpa langkah ini berkas sumber tetap sah tetapi sulit
  di-diff pada sesi berikutnya.
