MODUL 4 — PENGELOLAAN DATA DI LARAVEL


================================================================================
1.1  TUJUAN
================================================================================

Setelah mengikuti praktikum ini mahasiswa diharapkan dapat:

1. Menjelaskan perbedaan validasi sisi klien dan validasi sisi server serta
   menerapkan keduanya pada form barang.
2. Memindahkan aturan validasi dari Controller ke kelas Form Request dan
   menyesuaikan aturan `unique` saat pengubahan data.
3. Mengubah data barang memakai Query Builder, Eloquent, mass assignment, dan
   route model binding.
4. Menghapus data dengan membedakan hard delete dan soft delete, lalu memulihkan
   baris yang terhapus.
5. Menerapkan flash message berbasis session pada pola redirect setelah
   pengiriman form.
6. Menyusun relasi `hasMany`, `belongsTo`, dan `belongsToMany` beserta eager
   loading untuk menghindari masalah N+1.


================================================================================
1.2  ALAT DAN BAHAN
================================================================================

Hardware   : PC laboratorium.
Software   : Web server lokal XAMPP atau Laragon dengan PHP 8.3 (minimal 8.3.0),
             Composer 2.8 atau lebih baru, Laravel 13, MySQL 8.0, Visual Studio
             Code + ekstensi PHP Intelephense, peramban (Chrome/Firefox/Edge).
Berkas     : Modul 4 Praktikum — Pengelolaan Data di Laravel.

Proyek Lanjutan : inventaris-laravel — Sistem Inventaris Barang versi Laravel,
lanjutan Modul 3. Letakkan di dalam document root web server, misalnya
C:\xampp\htdocs\inventaris-laravel atau C:\laragon\www\inventaris-laravel.

Gunakan kembali basis data db_inventaris beserta tabel barang dan kategori dari
Modul 1 sampai Modul 3. Modul ini menambah satu kolom pada tabel barang, yaitu
deleted_at, serta dua tabel baru, yaitu pemasok dan barang_pemasok. Seluruh
perubahan itu dilakukan lewat berkas migrasi, sehingga tabel warisan tidak
dibuat ulang dan data yang sudah ada tetap utuh.

Sebelum mulai, pastikan proyek Modul 3 masih berjalan: halaman /barang terbuka,
tabel barang berisi 19 baris dengan total stok 438, dan tabel kategori berisi
3 baris. Angka itu dipakai sebagai pembanding pada seluruh pengujian modul ini.


================================================================================
1.3  LATIHAN TUGAS PENDAHULUAN
================================================================================

Kerjakan sebelum sesi praktikum dan kumpulkan jawabannya kepada asisten
praktikum pada awal sesi.

1.  Jelaskan perbedaan validasi sisi klien dan validasi sisi server, lalu
    sebutkan mengapa validasi sisi klien saja tidak cukup untuk form barang.
2.  Apa yang dimaksud atribut required, minlength, maxlength, min, dan max pada
    elemen input HTML5, dan mengapa atribut itu dapat dilewati pengguna?
3.  Jelaskan perbedaan aturan validasi required, nullable, dan sometimes.
4.  Apa fungsi aturan exists dan unique pada validasi Laravel? Sebutkan satu
    kolom pada tabel barang yang tepat memakai masing-masing aturan.
5.  Mengapa aturan unique pada kolom kode_barang harus diabaikan untuk baris
    yang sedang diubah, dan apa akibatnya bila tidak diabaikan?
6.  Apa keuntungan menempatkan aturan validasi pada kelas Form Request
    dibandingkan menulisnya langsung di dalam method Controller?
7.  Jelaskan perbedaan method update() pada Query Builder dan pada Eloquent
    model, terutama pada nilai balik dan penanganan penanda waktu.
8.  Apa itu mass assignment, dan mengapa $request->validated() lebih aman
    daripada $request->all() saat menyimpan hasil form?
9.  Apa fungsi route model binding, dan apa yang terjadi bila id pada URL tidak
    ditemukan di tabel?
10. Jelaskan perbedaan hard delete dan soft delete, serta sebutkan satu
    keuntungan soft delete pada aplikasi inventaris.
11. Apa fungsi method withTrashed(), onlyTrashed(), restore(), dan forceDelete()
    pada model yang memakai trait SoftDeletes?
12. Mengapa pemulihan data yang sudah di-soft delete tidak dapat memakai route
    model binding biasa?
13. Apa yang dimaksud flash message, dan mengapa pesan itu harus disimpan di
    session, bukan dikirim sebagai variabel biasa ke view?
14. Jelaskan pola redirect setelah pengiriman form (POST–Redirect–GET) dan apa
    masalah yang muncul bila sebuah form POST langsung mengembalikan view.
15. Jelaskan perbedaan relasi hasMany, belongsTo, dan belongsToMany, lalu
    berikan satu contoh pasangan tabel pada proyek inventaris untuk
    masing-masing.

Jawaban Latihan Tugas Pendahuluan

1.  Validasi sisi klien diperiksa oleh peramban memakai HTML5 atau JavaScript
    sebelum data dikirim, sedangkan validasi sisi server diperiksa oleh PHP
    setelah data tiba di server. Validasi sisi klien saja tidak cukup karena
    peramban dapat mematikan JavaScript, atribut HTML dapat dihapus lewat alat
    pengembang, dan permintaan dapat dikirim langsung tanpa melewati form.
    Server harus tetap memeriksa seluruh data karena server adalah pihak yang
    menyimpan data ke basis data.
2.  `required` mewajibkan kolom terisi, `minlength` dan `maxlength` membatasi
    panjang teks, sedangkan `min` dan `max` membatasi nilai angka. Semua atribut
    itu hanya diperiksa peramban, sehingga dapat dilewati dengan menghapus
    atributnya melalui alat pengembang atau dengan mengirim permintaan HTTP
    langsung memakai alat seperti curl. Karena itu aturan yang sama harus
    ditulis ulang pada validasi server.
3.  `required` menolak nilai kosong dan gagal bila kolom tidak dikirim.
    `nullable` mengizinkan nilai kosong, tetapi bila kolom berisi nilai, aturan
    lain setelahnya tetap diperiksa. `sometimes` hanya menjalankan aturan lain
    bila kolom tersebut benar-benar ada di dalam data yang dikirim, sehingga
    kolom yang tidak dikirim tidak dianggap salah.
4.  `exists` memeriksa bahwa nilai yang dikirim benar-benar ada pada tabel dan
    kolom acuan, misalnya `exists:kategori,id` pada kolom `id_kategori` agar
    kategori yang dipilih terdaftar. `unique` memeriksa bahwa nilai belum
    dipakai baris lain, misalnya `unique:barang,kode_barang` pada kolom
    `kode_barang` agar tidak ada dua barang berkode sama.
5.  Karena saat form ubah disimpan tanpa mengganti kode, nilai `kode_barang`
    yang dikirim sama dengan nilai yang sudah tersimpan pada baris itu sendiri.
    Aturan `unique` akan menganggapnya duplikat dan menolak penyimpanan, padahal
    tidak ada perubahan kode sama sekali. Karena itu aturan tersebut diberi
    `Rule::unique('barang', 'kode_barang')->ignore($barang->id)` supaya baris
    yang sedang diubah dikecualikan dari pemeriksaan.
6.  Aturan validasi menjadi terpisah dari logika tampilan dan penyimpanan,
    sehingga Controller tetap ringkas. Kelas Form Request dapat dipakai ulang,
    misalnya kelas aturan penambahan diwarisi oleh kelas aturan pengubahan yang
    hanya mengganti satu aturan. Pesan galat berbahasa Indonesia juga
    terkumpul pada satu tempat sehingga lebih mudah dirawat.
7.  `update()` pada Query Builder mengembalikan jumlah baris yang terpengaruh
    dan tidak menjalankan event model maupun penanda waktu otomatis.
    `update()` pada model Eloquent mengembalikan nilai boolean dan mengisi
    kolom penanda waktu bila model memakainya. Pada proyek inventaris penanda
    waktu dimatikan karena tabel `barang` hanya memiliki kolom `created_at`.
8.  Mass assignment adalah pengisian banyak atribut model sekaligus dari sebuah
    array. `$request->all()` memuat seluruh isian yang dikirim klien, termasuk
    kolom yang tidak ada pada form, misalnya `id` atau kolom internal lain.
    `$request->validated()` hanya memuat kolom yang lolos aturan validasi,
    sehingga kolom di luar daftar itu tidak pernah ikut tersimpan.
9.  Route model binding mengisi parameter rute dengan objek model secara
    otomatis berdasarkan kunci utama pada URL, misalnya `/barang/3` menjadi
    `Barang $barang` berisi baris id 3. Bila id tidak ditemukan, Laravel
    menghentikan permintaan dengan respons 404, bukan mengirim objek kosong.
10. Hard delete menghapus baris dari tabel secara permanen, sedangkan soft
    delete hanya mengisi kolom `deleted_at` sehingga baris tetap ada di tabel.
    Keuntungannya pada inventaris adalah data barang yang salah dihapus masih
    dapat dipulihkan dan riwayat mutasi tidak hilang, sementara daftar utama
    tetap bersih karena baris bertanda terhapus disaring otomatis.
11. `withTrashed()` mengambil seluruh baris termasuk yang sudah di-soft delete,
    `onlyTrashed()` hanya mengambil baris yang bertanda terhapus, `restore()`
    mengosongkan kembali kolom `deleted_at`, dan `forceDelete()` menghapus baris
    dari tabel secara permanen.
12. Karena route model binding otomatis menyaring baris yang bertanda terhapus,
    sehingga id barang di sampah tidak ditemukan dan permintaan berakhir dengan
    404. Pencarian harus dilakukan manual memakai `onlyTrashed()->findOrFail()`
    sebelum `restore()` dipanggil.
13. Flash message adalah pesan singkat yang ditampilkan satu kali setelah
    sebuah aksi berhasil atau gagal, misalnya konfirmasi penambahan barang.
    Pesan itu disimpan di session karena permintaan berikutnya adalah permintaan
    baru hasil pengalihan halaman, sehingga variabel biasa dari permintaan
    sebelumnya sudah tidak ada.
14. Pola POST–Redirect–GET berarti permintaan POST yang mengubah data diakhiri
    dengan pengalihan ke halaman lain memakai GET. Bila form POST langsung
    mengembalikan view, halaman terakhir yang dipegang peramban adalah hasil
    POST, sehingga menekan tombol muat ulang akan mengirim ulang data dan dapat
    menyimpan baris yang sama dua kali.
15. `hasMany` menyatakan satu baris memiliki banyak baris lain, misalnya satu
    kategori memiliki banyak barang. `belongsTo` adalah kebalikannya, misalnya
    satu barang dimiliki satu kategori. `belongsToMany` menyatakan hubungan
    banyak ke banyak melalui tabel pivot, misalnya satu barang dipasok banyak
    pemasok dan satu pemasok memasok banyak barang melalui tabel
    `barang_pemasok`.
