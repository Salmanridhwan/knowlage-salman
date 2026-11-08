

================================================================================
1.6  TUGAS AKHIR
================================================================================

Kerjakan soal berikut secara mandiri dan kumpulkan dalam bentuk laporan singkat.
Jawaban diambil dari keadaan proyek setelah Modul 6 dikerjakan.

Soal 1 — Membandingkan dua cara mengamankan rute API

Rute /api/barang dan /api/kategori pada modul ini belum memakai middleware token,
sehingga siapa pun yang dapat menjangkau server dapat membaca bahkan mengubah
data. Ada dua rancangan yang dapat dipilih. Rancangan pertama memasang middleware
`auth:sanctum` pada seluruh rute resource. Rancangan kedua memasangnya hanya pada
metode tulis, yaitu store, update, dan destroy. Bandingkan kedua rancangan,
tentukan pilihan Anda, dan jelaskan akibatnya pada aplikasi klien.

Jawaban Soal 1 — Membandingkan dua cara mengamankan rute API

Rancangan pertama menutup seluruh operasi, termasuk pembacaan. Klien wajib
mengirim token pada setiap permintaan, dan permintaan tanpa token dijawab 401.
Rancangan kedua membiarkan pembacaan terbuka, sedangkan penulisan ditolak 401
tanpa token.

Pilihan yang lebih tepat untuk proyek ini adalah rancangan kedua, dengan satu
syarat tambahan. Data inventaris mengandung harga dan jumlah stok, sehingga
pembacaan terbuka tetap membocorkan informasi internal. Karena itu pembacaan
sebaiknya dibuka hanya untuk endpoint yang memang dipakai halaman publik, yaitu
ringkasan beranda. Endpoint daftar dan detail tetap ditutup.

Alasannya bersifat teknis dan praktis sekaligus. Token pada proyek ini dikelola
Sanctum dan belum pernah diterbitkan karena belum ada halaman pembuat token.
Menutup seluruh rute tanpa menyediakan cara memperoleh token akan membuat
pengujian mahasiswa berhenti di 401 tanpa jalan keluar. Rancangan kedua
memungkinkan pengujian baca tetap berjalan sambil memperlihatkan perilaku 401 pada
operasi tulis, sehingga materi tetap tersampaikan.

Akibatnya pada klien perlu dinyatakan jelas. Klien yang hanya membaca tidak
memerlukan token. Klien yang menulis wajib menyimpan token dan mengirimkannya
pada header `Authorization: Bearer <token>`. Bila token kedaluwarsa, klien
menerima 401 dan harus meminta token baru. Rancangan pertama menuntut syarat yang
sama untuk semua permintaan, sehingga lebih sederhana bagi klien, tetapi menutup
pembacaan publik dan menambah satu langkah sebelum pengujian pertama dapat
dilakukan.

Soal 2 — Membandingkan bentuk response berhalaman

Proyek ini mengirim daftar data pada kunci `data` dan informasi halaman pada kunci
`meta`. Laravel menyediakan pilihan lain, yaitu mengirim objek paginator apa
adanya sehingga body berisi kunci `current_page`, `data`, `per_page`, dan `total`
pada satu tingkat. Bandingkan kedua bentuk itu dari sisi klien dan dari sisi
keseragaman, lalu tentukan bentuk yang sebaiknya dipakai pada Modul 12 ketika
frontend mengonsumsi API ini.

Jawaban Soal 2 — Membandingkan bentuk response berhalaman

Bentuk yang dipakai proyek ini menempatkan daftar pada `data` dan informasi
halaman pada `meta`. Kelebihannya, klien hanya perlu satu pola untuk seluruh
endpoint. Endpoint yang tidak berhalaman tetap memakai `data` berisi array atau
objek, dan endpoint berhalaman menambahkan `meta` tanpa mengubah letak `data`.
Kekurangannya, satu lapisan informasi tambahan perlu ditulis dan dirawat sendiri,
yaitu pemetaan current_page, per_page, total, dan last_page dari paginator.

Bentuk paginator apa adanya lebih singkat ditulis di controller karena cukup
mengembalikan objek hasil `paginate()`. Kelemahannya, letak data berpindah. Pada
response berhalaman, daftar berada pada `data.data`, sedangkan pada response satu
objek, data berada pada `data`. Klien harus memeriksa bentuk terlebih dahulu.
Bentuk itu juga membawa kunci lain seperti `first_page_url` dan `links`, yang
jarang dipakai tetapi menambah ukuran body.

Untuk Modul 12, bentuk yang dipakai proyek ini lebih tepat dipertahankan. Frontend
yang mengonsumsi API akan menulis satu fungsi pembaca response untuk seluruh
endpoint. Fungsi itu cukup membaca `success`, `message`, `data`, dan `meta` bila
ada. Dengan bentuk paginator apa adanya, fungsi tersebut harus memiliki cabang
khusus untuk endpoint berhalaman, dan cabang itulah yang biasanya menjadi sumber
kesalahan pada integrasi.

Yang perlu diperbaiki dari bentuk sekarang bukan letak datanya, melainkan
kelengkapan meta. Kunci `meta` sebaiknya selalu ada, walaupun bernilai null, agar
klien tidak perlu memeriksa keberadaan kunci. Pada modul ini `meta` hanya dikirim
ketika berisi data, dan perilaku itu perlu dicatat sebagai keputusan yang dapat
ditinjau ulang.

Soal 3 — Menangani kode barang yang sudah dihapus lunak

Pada pengujian modul ini, kode barang BRG-020 tidak dapat dipakai lagi setelah
barangnya dihapus, karena permintaan tambah dijawab 422 dengan pesan kode barang
sudah dipakai. Jelaskan penyebabnya, lalu usulkan dua cara menanganinya beserta
akibat masing-masing.

Jawaban Soal 3 — Menangani kode barang yang sudah dihapus lunak

Penyebabnya, tabel barang memakai penghapusan lunak. Baris yang dihapus tidak
hilang, melainkan diisi kolom `deleted_at`. Aturan validasi
`unique:barang,kode_barang` menjalankan kueri ke tabel tanpa memandang kolom itu,
sehingga baris bertanda terhapus tetap dihitung sebagai pemakai kode. Eloquent
menyembunyikan baris tersebut dari pembacaan biasa, tetapi validasi tidak memakai
Eloquent, sehingga kedua pandangan itu berbeda.

Cara pertama, baris lama dihapus permanen sebelum kode dipakai lagi. Caranya
dengan `forceDelete()` pada model atau dengan menghapus baris lewat basis data.
Keuntungannya, aturan validasi tidak perlu diubah dan riwayat data tetap bersih
dari baris yatim. Kerugiannya, penghapusan permanen menghilangkan riwayat sehingga
data yang salah terhapus tidak dapat dipulihkan. Cara ini juga tidak dapat
dijalankan pengguna biasa karena membutuhkan akses khusus.

Cara kedua, aturan keunikan dipersempit ke baris yang belum terhapus. Pada Laravel,
hal itu dilakukan dengan menambahkan kondisi pada aturan unique, misalnya
`Rule::unique('barang', 'kode_barang')->whereNull('deleted_at')`. Keuntungannya,
kode barang dapat dipakai ulang tanpa kehilangan riwayat. Kerugiannya, tabel dapat
berisi dua baris dengan kode yang sama, yaitu satu baris aktif dan satu baris
terhapus. Laporan yang menjumlahkan seluruh baris tanpa menyaring `deleted_at`
akan menghitung data ganda.

Pilihan yang lebih aman untuk proyek ini adalah cara kedua dengan satu tambahan,
yaitu memulihkan baris lama alih-alih membuat baris baru ketika kode yang sama
dikirim. Dengan cara itu, satu kode hanya memiliki satu baris pada setiap saat,
riwayat tetap tersimpan, dan laporan tidak menghitung ganda. Harga yang dibayar
adalah satu pemeriksaan tambahan pada method store sebelum data disimpan.
