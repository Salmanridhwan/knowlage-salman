

================================================================================
1.4.5  Standardisasi API Response dan HTTP Status Codes
================================================================================

a. Alasan bentuk response dibakukan

Klien API menulis satu potong kode untuk membaca jawaban. Bila setiap endpoint
memakai bentuk berbeda, klien memerlukan penanganan khusus per endpoint, dan
kesalahan baca terjadi justru pada kondisi gagal ketika informasi paling
dibutuhkan. Proyek ini membakukan satu bentuk untuk seluruh endpoint.

b. Komponen bentuk response

| Kunci | Wajib | Isi |
|---|---|---|
| success | ya | true bila permintaan berhasil, false bila gagal |
| message | ya | keterangan singkat untuk dibaca pengembang |
| data | ya | muatan, berupa objek, array, atau null |
| errors | tidak | rincian kesalahan per kolom, hanya pada kegagalan validasi |
| meta | tidak | informasi halaman, hanya pada response berdaftar |

Kunci `data` tetap dikirim walaupun isinya null supaya klien tidak perlu memeriksa
keberadaan kunci sebelum membacanya. Kunci `errors` dan `meta` hanya dikirim saat
relevan agar body tidak membawa bagian kosong yang tidak dipakai.

c. Kelas pembungkus ApiResponse

Supaya bentuk di atas tidak ditulis ulang di setiap method, proyek ini memakai
satu kelas pembungkus, yaitu app/Support/ApiResponse.php.

[GAMBAR 6.11 — Panel editor kode yang menampilkan bagian pembuka kelas
ApiResponse beserta method success yang menyusun kunci success, message, data,
dan meta opsional.]
Gambar 6.11 Standardisasi API Response dan HTTP Status Codes

[GAMBAR 6.11b — Panel editor kode yang menampilkan method success secara lengkap,
termasuk pemeriksaan agar kunci meta hanya ditambahkan ketika berisi data.]
Gambar 6.11 Standardisasi API Response dan HTTP Status Codes

[GAMBAR 6.11c — Panel editor kode yang menampilkan method error yang menyusun
kunci success bernilai false, message, data bernilai null, dan errors.]
Gambar 6.11 Standardisasi API Response dan HTTP Status Codes

Method `success` menerima empat parameter, yaitu data, message, kode status, dan
meta. Nilai bawaannya 200 sehingga pemanggil hanya perlu menyebutkan kode status
ketika berbeda, misalnya 201 pada store. Method `error` selalu mengirim
`data` bernilai null dan menyertakan kunci errors bila rincian kesalahan tersedia.
Dengan susunan itu, mengubah bentuk response cukup dilakukan di satu berkas.

d. Penanganan galat terpusat

Validasi yang gagal dan data yang tidak ditemukan dilempar sebagai pengecualian
oleh Laravel. Bila dibiarkan, pengecualian itu dijawab dengan halaman HTML yang
memuat jejak kode. Proyek ini menangkapnya di satu tempat, yaitu bootstrap/app.php.

[GAMBAR 6.12 — Panel editor kode yang menampilkan blok withExceptions pada
bootstrap/app.php, memuat shouldRenderJsonWhen dan penanganan berurutan untuk
ValidationException, AuthenticationException, ModelNotFoundException,
HttpExceptionInterface, dan galat lain.]
Gambar 6.12 Standardisasi API Response dan HTTP Status Codes

Tiga hal perlu diperhatikan dari kutipan itu. Pertama, `shouldRenderJsonWhen`
membuat Laravel memilih jawaban JSON untuk seluruh permintaan ke `api/*`. Kedua,
urutan pemeriksaan penting karena `ValidationException` harus diperiksa sebelum
penanganan umum, sebab kelas itu bukan turunan HttpException. Ketiga, fungsi
penangan mengembalikan null untuk halaman web, sehingga halaman HTML aplikasi
tetap ditangani Laravel seperti biasa dan tidak berubah menjadi JSON.

| Keadaan | Pengecualian | Jawaban |
|---|---|---|
| validasi gagal | ValidationException | 422 dengan rincian errors per kolom |
| tanpa token | AuthenticationException | 401 |
| data tidak ditemukan | ModelNotFoundException | 404 |
| metode atau alamat salah | HttpExceptionInterface | 405 atau 404 sesuai kode aslinya |
| galat tak terduga | Throwable lain | 500 tanpa rincian internal |

e. Kode status untuk setiap kondisi

| Aksi | Kondisi | Kode |
|---|---|---|
| index | berhasil | 200 |
| show | berhasil | 200 |
| show | data tidak ada | 404 |
| store | berhasil dibuat | 201 |
| store | validasi gagal | 422 |
| update | berhasil | 200 |
| update | data tidak ada | 404 |
| destroy | berhasil | 200 |
| destroy | data tidak ada | 404 |
| destroy kategori | masih dipakai barang | 409 |
| rute terlindungi | tanpa token | 401 |
| rute apa pun | salah metode | 405 |

f. Bukti setiap kondisi

Bentuk jawaban untuk daftar data diuji dengan permintaan berikut.

```text
C:\inventaris-laravel> curl -s -i -H "Accept: application/json" "http://127.0.0.1:8000/api/barang?per_page=2"
```

[GAMBAR 6.13 — Tangkapan layar terminal berisi baris status 200 OK dan awal body
JSON berisi kunci success, message, dan permulaan array data.]
Gambar 6.13 Standardisasi API Response dan HTTP Status Codes

[GAMBAR 6.13b — Lanjutan tangkapan layar yang memperlihatkan isi kedua objek
barang beserta objek kategori di dalamnya.]
Gambar 6.13 Standardisasi API Response dan HTTP Status Codes

[GAMBAR 6.13c — Lanjutan tangkapan layar yang memperlihatkan kunci meta berisi
current_page, per_page, total, dan last_page.]
Gambar 6.13 Standardisasi API Response dan HTTP Status Codes

Kunci meta pada gambar terakhir memperlihatkan `total` bernilai 19 dan `per_page`
bernilai 2, sehingga jumlah halaman menjadi 10. Klien dapat memakai angka itu
untuk menyusun tombol halaman tanpa meminta ulang seluruh data.

Penambahan data diuji dengan body JSON yang lengkap. Jawaban yang diharapkan
berkode 201 dan memuat barang yang baru dibuat.

[GAMBAR 6.14 — Tangkapan layar terminal berisi baris status 201 Created dan body
JSON berisi data barang baru, lengkap dengan pengenal, kolom created_at, dan
objek kategori.]
Gambar 6.14 Standardisasi API Response dan HTTP Status Codes

Pengujian kegagalan validasi memakai body yang sengaja salah pada beberapa kolom
sekaligus, yaitu kode barang dan nama barang kosong, kategori bernilai 99 yang
tidak ada, stok bernilai negatif, dan harga berupa teks.

[GAMBAR 6.15 — Tangkapan layar terminal berisi baris status 422 Unprocessable
Content dan body JSON berisi kunci errors dengan pesan untuk kode barang, nama
barang, kategori, stok, dan harga.]
Gambar 6.15 Standardisasi API Response dan HTTP Status Codes

Jawaban itu memperlihatkan dua hal. Pertama, kelima kesalahan dilaporkan
sekaligus, bukan satu per satu, sehingga klien dapat menandai seluruh kolom yang
salah. Kedua, pesan yang terbaca berbahasa Indonesia, misalnya "Kolom kode barang
wajib diisi". Pesan bawaan Laravel berbahasa Inggris, sehingga proyek ini
menambahkan `APP_LOCALE=id` pada .env dan berkas lang/id/validation.php yang
memuat aturan yang dipakai proyek. Aturan yang tidak tercantum pada berkas itu
otomatis memakai pesan bawaan, sehingga tidak perlu menyalin seluruh berkas
terjemahan.

Data yang tidak ada diuji dengan pengenal 999.

[GAMBAR 6.16 — Tangkapan layar terminal berisi baris status 404 Not Found dan body
JSON berisi success bernilai false, data bernilai null, serta pesan bahwa sumber
daya tidak ditemukan.]
Gambar 6.16 Standardisasi API Response dan HTTP Status Codes

Bagian yang perlu diperhatikan, kode 404 di sini berasal dari route model binding,
bukan dari pemeriksaan manual di dalam controller. Pesan yang muncul adalah pesan
umum penanganan galat, sedangkan `data` tetap dikirim bernilai null supaya bentuk
response tidak berubah.

Rute terlindungi diuji tanpa menyertakan token.

[GAMBAR 6.17 — Tangkapan layar terminal berisi baris status 401 Unauthorized dan
body JSON berisi pesan bahwa permintaan tidak terautentikasi.]
Gambar 6.17 Standardisasi API Response dan HTTP Status Codes

Penolakan penghapusan kategori diuji pada kategori yang masih dipakai, yaitu
kategori 1 dengan 8 barang.

[GAMBAR 6.18 — Tangkapan layar terminal berisi baris status 409 Conflict dan body
JSON berisi pesan bahwa kategori masih dipakai oleh barang sehingga tidak dapat
dihapus.]
Gambar 6.18 Standardisasi API Response dan HTTP Status Codes

g. Temuan pengujian tentang header Accept

Materi umum menyatakan bahwa permintaan tanpa header `Accept: application/json`
akan dijawab dengan pengalihan 302. Klaim itu diuji ulang pada proyek ini, dan
hasilnya berbeda untuk rute API. Karena bootstrap/app.php memaksa jawaban JSON
untuk seluruh alamat `api/*` lewat `shouldRenderJsonWhen`, permintaan POST tanpa
header itu tetap dijawab 422 berisi JSON yang sama.

```text
C:\inventaris-laravel> curl -s -i -X POST -H "Content-Type: application/json" -d "{\"kode_barang\":\"\",\"nama_barang\":\"\"}" http://127.0.0.1:8000/api/barang
```

```text
HTTP/1.1 422 Unprocessable Content
Content-Type: application/json

{"success":false,"message":"Validasi gagal.","data":null,"errors":{"kode_barang":["Kolom kode barang wajib diisi."],"nama_barang":["Kolom nama barang wajib diisi."],"id_kategori":["Kolom kategori wajib diisi."],"harga":["Kolom harga wajib diisi."]}}
```

Kesimpulannya, header Accept tetap perlu dikirim sebagai kebiasaan yang benar,
terutama ketika klien memanggil rute web yang memakai sesi, tetapi pada proyek ini
kebijakan JSON untuk `api/*` sudah menjamin bentuk jawaban.

h. Praktik yang perlu dihindari

Tiga kebiasaan berikut merusak manfaat standardisasi. Pertama, mengembalikan 200
untuk kegagalan supaya klien tidak menampilkan galat. Kedua, mengirim seluruh
kolom model, termasuk kolom sensitif seperti kata sandi, ke dalam response.
Ketiga, menampilkan pesan pengecualian apa adanya sehingga nama tabel, potongan
kueri, dan lokasi berkas server terbaca klien. Pada proyek ini kolom sensitif
tidak pernah dikirim karena model User tidak dipakai pada endpoint data, dan
galat tak terduga dijawab dengan pesan umum.
