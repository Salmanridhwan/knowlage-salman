

================================================================================
1.4.6  Pengujian API Menggunakan Postman
================================================================================

a. Mengapa perlu API client

Peramban hanya mengirim GET ketika alamat diketik pada address bar. Peramban juga
tidak menyediakan cara menyusun body dan header secara bebas. Padahal endpoint
POST, PUT, PATCH, dan DELETE memerlukan body serta header tertentu. Karena itu
pengujian API memakai API client, yaitu program yang menyusun permintaan HTTP
secara terarah. Postman adalah salah satu API client yang paling banyak dipakai.
Insomnia dan curl dapat menggantikannya.

b. Bagian antarmuka Postman yang dipakai

1. Pemilih metode, untuk menentukan GET, POST, PUT, PATCH, atau DELETE.
2. Kolom URL, untuk menuliskan alamat endpoint.
3. Tombol Send, untuk mengirim permintaan.
4. Tab Params, untuk menambahkan query string seperti `per_page` dan `search`.
5. Tab Headers, untuk menambahkan `Accept` dan `Content-Type`.
6. Tab Body, dengan pilihan raw dan format JSON untuk mengirim data.
7. Panel Response, yang menampilkan Body, Cookies, Headers, dan Test Results.
8. Baris status, yang menampilkan kode status, waktu tanggap, dan ukuran respons.

c. Persiapan pengujian

Server pengembangan harus berjalan lebih dulu, karena Postman tidak menjalankan
aplikasi.

```text
C:\inventaris-laravel> php artisan serve
```

Setelah perintah itu, alamat `http://127.0.0.1:8000` siap menerima permintaan.
Postman dibuka, lalu dibuat satu workspace baru bernama Praktikum PABW. Koleksi
pengujian diimpor dari berkas
`postman/inventaris-barang-modul6.postman_collection.json` yang disertakan pada
modul ini.

[GAMBAR 6.19 — Panel editor kode yang menampilkan sebagian isi berkas koleksi
Postman, memuat kunci baseUrl, satu permintaan GET daftar barang, dan satu
permintaan POST tambah barang beserta body JSON-nya.]
Gambar 6.19 Pengujian API Menggunakan Postman

Koleksi itu memuat sebelas permintaan berurutan, mulai dari membaca daftar sampai
menguji penolakan 401. Variabel koleksi `baseUrl` berisi
`http://localhost:8000/api`, sehingga alamat tidak perlu ditulis ulang pada setiap
permintaan. Variabel `idBaru` diisi otomatis oleh permintaan nomor 5 lewat skrip
pengujian.

d. Konfigurasi header

Dua header dipakai pada hampir seluruh permintaan. `Accept: application/json`
menyatakan bahwa klien mengharapkan JSON. `Content-Type: application/json`
menyatakan bahwa body yang dikirim berbentuk JSON. Keduanya dapat disimpan pada
tingkat koleksi lewat menu Collection, Edit, Headers, sehingga seluruh permintaan
di dalamnya mewarisi header yang sama.

e. Simulasi permintaan untuk setiap metode

1. GET daftar. Metode GET, alamat `{{baseUrl}}/barang`, tab Params diisi
   `per_page` bernilai 3.
2. GET dengan pencarian. Metode GET, alamat `{{baseUrl}}/barang`, tab Params diisi
   `search` bernilai plastik.
3. GET satu data. Metode GET, alamat `{{baseUrl}}/barang/1`.
4. POST. Metode POST, alamat `{{baseUrl}}/barang`, tab Body dipilih raw dan JSON,
   lalu diisi enam kolom barang.
5. PATCH. Metode PATCH, alamat `{{baseUrl}}/barang/{{idBaru}}`, body hanya berisi
   `stok`.
6. DELETE. Metode DELETE, alamat `{{baseUrl}}/barang/{{idBaru}}` tanpa body.

Pada langkah 4, tombol Send menghasilkan 201 bila data valid, dan 422 bila data
tidak lolos validasi. Kedua hasil itu diuji pada modul ini, sehingga mahasiswa
melihat sendiri bahwa kode status berubah sesuai isi body, bukan sesuai metode.

f. Membaca response

Panel Response menampilkan body yang sudah ditata, header jawaban, dan hasil
skrip pengujian. Baris status menampilkan kode, waktu tanggap, dan ukuran.
Pembacaan yang benar dimulai dari kode status, lalu kunci `success`, baru kemudian
isi `data`. Urutan itu penting karena body pada kondisi gagal tetap berbentuk
JSON yang sah dan dapat menyesatkan bila dibaca dari isi `data` saja.

Skrip pengujian pada koleksi memakai dua bentuk pemeriksaan. Bentuk pertama
memeriksa kode status, misalnya `pm.response.to.have.status(201)`. Bentuk kedua
memeriksa isi body, misalnya `pm.expect(pm.response.json().success).to.eql(true)`.
Hasilnya tampil pada tab Test Results, sehingga satu kali Run Collection
menghasilkan laporan lulus atau gagal untuk seluruh endpoint.

g. Mengukur waktu tanggap

Waktu tanggap dibaca dari baris status Postman. Pada modul ini pengukuran juga
dilakukan dengan curl supaya angkanya dapat dicatat berulang dengan perintah yang
sama.

```text
C:\inventaris-laravel> curl -s -o NUL -w "%{http_code} %{time_total} detik" -H "Accept: application/json" "http://127.0.0.1:8000/api/barang?per_page=3"
```

[GAMBAR 6.20 — Tangkapan layar terminal berisi tiga kali pengukuran waktu tanggap
endpoint daftar barang, seluruhnya berkode 200 dengan waktu antara 0,44 dan 0,52
detik.]
Gambar 6.20 Pengujian API Menggunakan Postman

Angka yang terbaca adalah 0,52 detik, 0,44 detik, dan 0,45 detik. Angka itu wajar
untuk `php artisan serve` yang menjalankan satu proses PHP tanpa penyeimbang
beban. Patokan umum yang dapat dipakai: di bawah 200 milidetik tergolong cepat,
200 sampai 500 milidetik tergolong wajar, dan di atas 1000 milidetik perlu
diperiksa. Angka pada modul ini berada di batas atas rentang wajar, dan sebagian
waktunya terpakai untuk memuat Laravel pada setiap permintaan.

h. Pengujian dengan curl bila Postman tidak tersedia

Seluruh pengujian pada modul ini dapat dikerjakan tanpa Postman. Perintah curl
untuk membaca, menambah, mengubah, dan menghapus data sebagai berikut.

```text
curl -s -i -H "Accept: application/json" "http://127.0.0.1:8000/api/barang?per_page=3"
curl -s -i -X POST -H "Accept: application/json" -H "Content-Type: application/json" -d "{\"kode_barang\":\"BRG-020\",\"nama_barang\":\"Kertas HVS A4 80 g\",\"id_kategori\":1,\"stok\":25,\"satuan\":\"rim\",\"harga\":52000}" http://127.0.0.1:8000/api/barang
curl -s -i -X PATCH -H "Accept: application/json" -H "Content-Type: application/json" -d "{\"stok\":30}" http://127.0.0.1:8000/api/barang/20
curl -s -i -X DELETE -H "Accept: application/json" http://127.0.0.1:8000/api/barang/20
```

Pada Windows, tanda kutip di dalam body perlu ditulis sebagai `\"` seperti contoh
di atas. Bila memakai Command Prompt, seluruh body dapat diapit tanda kutip ganda
dan tanda kutip di dalamnya ditulis dua kali.

i. Kode status yang lazim ditemui saat pengujian

| Kode | Arti pada pengujian |
|---|---|
| 200 | permintaan berhasil, body berisi data |
| 201 | data baru berhasil dibuat |
| 401 | token tidak dikirim atau tidak sah |
| 404 | pengenal data tidak ada, atau alamat salah |
| 405 | metode tidak sesuai dengan rute |
| 409 | permintaan bertentangan dengan keadaan data |
| 422 | data tidak lolos validasi, rincian ada pada kunci errors |
| 500 | galat di sisi server, periksa berkas log |


================================================================================
1.4.7  Praktik Integrasi CRUD melalui REST API
================================================================================

a. Pemetaan operasi ke endpoint

| Operasi | Metode | Endpoint | Aksi |
|---|---|---|---|
| Read daftar | GET | /api/barang | index |
| Read satu | GET | /api/barang/{barang} | show |
| Create | POST | /api/barang | store |
| Update | PUT atau PATCH | /api/barang/{barang} | update |
| Delete | DELETE | /api/barang/{barang} | destroy |

Seluruh operasi bekerja pada tabel yang sudah ada sejak Modul 4. Modul ini tidak
menambah kolom maupun tabel, sehingga tidak ada migrasi yang dijalankan.

b. Fase baca: daftar dengan pencarian dan pagination

Aksi index menerima kata kunci dan jumlah baris per halaman. Pengujian memakai
kata kunci plastik untuk memastikan filter benar-benar bekerja pada kolom nama.

```text
C:\inventaris-laravel> curl -s -i -H "Accept: application/json" "http://127.0.0.1:8000/api/barang?search=plastik&per_page=5"
```

[GAMBAR 6.21 — Tangkapan layar terminal berisi baris status 200 OK dan awal body
JSON hasil pencarian kata kunci plastik.]
Gambar 6.21 Praktik Integrasi CRUD melalui REST API

[GAMBAR 6.21b — Lanjutan tangkapan layar yang memperlihatkan dua objek barang
hasil pencarian, yaitu Ember Plastik 10 L dan Map Folder Plastik.]
Gambar 6.21 Praktik Integrasi CRUD melalui REST API

[GAMBAR 6.21c — Lanjutan tangkapan layar yang memperlihatkan kunci meta dengan
total bernilai 2 dan last_page bernilai 1.]
Gambar 6.21 Praktik Integrasi CRUD melalui REST API

Hasil itu memperlihatkan filter bekerja: dari 19 baris, hanya dua baris yang
memuat kata plastik. Nilai `total` pada meta juga berubah menjadi 2, bukan 19,
karena paginator menghitung hasil setelah filter diterapkan. Perilaku itu penting
bagi klien, sebab jumlah halaman harus dihitung dari hasil filter, bukan dari
seluruh tabel.

c. Fase baca: satu data

Aksi show memakai route model binding. Alamat `/api/barang/1` menghasilkan data
barang 1, sedangkan `/api/barang/999` menghasilkan 404 seperti pada Gambar 6.16.
Tidak ada pemeriksaan manual di dalam controller karena Laravel sudah melakukannya
sebelum method dipanggil. Konsekuensinya, method show hanya berisi satu baris
pengembalian response.

d. Fase tambah data

Body permintaan dikirim dalam bentuk JSON. Validasi memeriksa enam kolom, termasuk
keunikan kode barang dan keberadaan kategori yang dipilih. Jawaban berhasil
berkode 201 seperti pada Gambar 6.14. Bila kode barang sudah dipakai, jawaban
berkode 422 dengan pesan bahwa kode barang sudah dipakai. Bila kategori yang
dipilih tidak ada, pesan yang muncul menyebut kategori tidak ada di basis data,
bukan pesan galat basis data.

e. Fase ubah data

Pembaruan diuji dengan PATCH yang hanya mengirim dua kolom, yaitu stok dan harga.
Kolom lain tidak dikirim dan tidak berubah.

```text
C:\inventaris-laravel> curl -s -i -X PUT -H "Accept: application/json" -H "Content-Type: application/json" -d "{\"stok\":30,\"harga\":55000}" http://127.0.0.1:8000/api/barang/20
```

[GAMBAR 6.22 — Tangkapan layar terminal berisi baris status 200 OK dan body JSON
berisi barang yang baru diubah, memperlihatkan stok 30, harga 55000.00, serta
kolom created_at dan deleted_at.]
Gambar 6.22 Praktik Integrasi CRUD melalui REST API

Nilai harga terbaca `"55000.00"` sebagai teks. Itu bukan kesalahan, melainkan
akibat kolom `harga` bertipe decimal di MySQL. Driver basis data mengembalikan
nilai decimal sebagai string untuk menjaga ketepatan angka. Klien yang
memerlukan perhitungan uang sebaiknya mengubahnya ke bilangan dengan bantuan
pustaka desimal, bukan mengubahnya menjadi bilangan pecahan biasa.

Kolom `kode_barang` dan `nama_barang` tetap seperti sebelumnya karena tidak
dikirim. Perilaku itu berasal dari aturan `sometimes` pada method update. Bila
aturan itu diganti menjadi `required`, permintaan yang hanya mengirim stok akan
ditolak 422.

f. Fase hapus data

Penghapusan diuji dengan metode DELETE, lalu data yang sama dibaca ulang.

```text
C:\inventaris-laravel> curl -s -i -X DELETE -H "Accept: application/json" http://127.0.0.1:8000/api/barang/20
C:\inventaris-laravel> curl -s -i -H "Accept: application/json" http://127.0.0.1:8000/api/barang/20
```

[GAMBAR 6.23 — Tangkapan layar terminal berisi dua permintaan berurutan, yaitu
penghapusan yang dijawab 200 OK dengan pengenal barang, lalu pembacaan ulang yang
dijawab 404 Not Found.]
Gambar 6.23 Praktik Integrasi CRUD melalui REST API

Jawaban pertama berisi kode 200 beserta pengenal barang yang dihapus. Jawaban
kedua berisi 404 karena baris itu sudah bertanda terhapus. Perilaku DELETE pada
modul ini idempotent dalam arti keadaan akhirnya sama, yaitu data tidak lagi
tersedia, walaupun permintaan kedua dijawab 404, bukan 200. Pilihan itu diambil
supaya klien mengetahui bahwa data yang hendak dihapus memang sudah tidak ada.

g. Akibat penghapusan lunak pada aturan keunikan

Tabel barang memakai penghapusan lunak, sehingga baris yang dihapus tetap berada
di tabel dengan kolom `deleted_at` terisi. Aturan `unique:barang,kode_barang`
memeriksa seluruh baris, termasuk yang sudah terhapus. Pada pengujian modul ini,
kode barang BRG-020 yang sudah dihapus tidak dapat dipakai lagi dan permintaan
tambah dijawab 422 dengan pesan kode barang sudah dipakai. Untuk memakainya lagi,
baris lama harus dihapus permanen lebih dulu. Perilaku ini perlu diketahui agar
mahasiswa tidak menyimpulkan validasi keunikan rusak.

h. Kesalahan umum pada integrasi CRUD

1. Mempercayai data dari klien dan menyimpannya tanpa validasi.
2. Mengembalikan 200 untuk semua kondisi, termasuk kegagalan.
3. Mengembalikan seluruh isi tabel tanpa pagination.
4. Melewatkan pemeriksaan keberadaan data sebelum mengubah atau menghapus.
5. Menaruh kueri dan logika bisnis yang panjang di dalam controller.
6. Tidak memeriksa hak akses, sehingga pengguna tanpa izin dapat mengubah data.

Poin keenam belum sepenuhnya ditutup oleh modul ini. Rute barang dan kategori pada
routes/api.php belum memakai middleware token, sehingga siapa pun yang dapat
menjangkau server dapat mengubah data. Pembatasan itu menjadi bahan Tugas Akhir,
dan penyelesaiannya dipelajari pada Modul 10 ketika token JWT dibahas untuk
Node.js.
