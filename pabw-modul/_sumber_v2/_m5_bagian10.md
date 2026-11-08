

================================================================================
1.6  TUGAS AKHIR
================================================================================

Kerjakan soal berikut pada proyek inventaris-laravel yang sama; kumpulkan berkas
jawaban, keluaran terminal, dan tangkapan layar.

Soal 1 — Menilai kecukupan proteksi yang hanya mengatur tampilan

Sebuah kelompok mahasiswa mengamankan halaman /barang/sampah dengan cara
menyembunyikan tautan menu bagi akun berperan staf, tanpa memasang middleware
`admin` pada rutenya. Jelaskan mengapa cara itu belum mengamankan halaman
tersebut, uraikan langkah yang dapat dilakukan pengguna biasa untuk tetap
membukanya, lalu bandingkan akibatnya dengan pemasangan middleware dari sisi
kode tanggapan server dan dari sisi pengalaman pengguna. Jelaskan pula mengapa
penolakan untuk pengguna yang sudah login sebaiknya memakai kode 403 dan bukan
401, serta kaitkan jawaban Anda dengan prinsip bahwa keamanan harus diperiksa di
sisi server. Tulis dalam 300 sampai 400 kata.

Jawaban Soal 1 — Menilai kecukupan proteksi yang hanya mengatur tampilan

Menyembunyikan tautan menu tidak mengamankan halaman, karena yang disembunyikan
hanya jalan pintas menuju halaman itu, bukan halamannya. Tautan pada bilah
navigasi dirender oleh Blade di sisi server, tetapi hasilnya dikirim sebagai
HTML ke peramban pengguna. Pengguna berperan staf tetap dapat mengetik alamat
`http://127.0.0.1:8000/barang/sampah` pada bilah alamat, menyimpan alamat itu
dari sesi sebelumnya, atau membuka riwayat peramban. Bila rute itu tidak
dilindungi middleware, permintaan tersebut diproses seperti permintaan biasa:
controller `BarangController@method sampah` dijalankan, data barang terhapus
dibaca dari basis data, dan halaman lengkap dikembalikan dengan kode 200.

Akibatnya berbeda jauh dibandingkan pemasangan middleware. Dengan middleware
`admin`, permintaan berhenti sebelum mencapai controller. Server menjawab dengan
kode 403 dan halaman penolakan, sehingga tidak ada satu baris data pun yang
dibaca atau dikirim. Pada pengujian modul ini, akun staf menerima kode 403 pada
alamat tersebut, sedangkan akun admin menerima kode 200. Perbedaan kode
tanggapan itu penting karena menjadi bukti bahwa pemeriksaan terjadi di server,
bukan di tampilan.

Dari sisi pengalaman pengguna, kedua cara memang terlihat serupa bagi pengguna
yang menaati alur: menu tidak tampak, sehingga ia tidak pernah membuka halaman
itu. Perbedaannya baru terasa ketika seseorang mencoba membukanya langsung. Pada
cara pertama, halaman terbuka dan data bocor; pada cara kedua, pengguna menerima
penjelasan bahwa ia tidak berhak. Karena itu praktik yang benar adalah
melakukan keduanya: menyembunyikan menu agar pengguna tidak salah langkah, dan
memasang middleware agar permintaan langsung tetap ditolak.

Kode penolakan yang tepat bergantung pada keadaan pengguna. Kode 401 Unauthorized
berarti permintaan belum disertai bukti identitas yang sah, sehingga tanggapan
yang tepat adalah meminta pengguna login. Kode 403 Forbidden berarti identitas
pengguna sudah diketahui dan sah, tetapi ia tidak memiliki izin. Memakai 401
untuk pengguna yang sudah login akan menyesatkan, karena aplikasi akan
mengarahkannya ke halaman login berulang kali tanpa pernah menjelaskan bahwa
masalahnya adalah peran, bukan status login. Inilah sebabnya middleware `auth`
dan middleware peran dipisahkan: yang pertama menangani identitas, yang kedua
menangani izin.

Soal 2 — Menganalisis risiko pemasangan paket yang menimpa berkas proyek

Pada praktikum ini, `php artisan breeze:install blade` menimpa `routes/web.php`
dan `resources/views/layouts/app.blade.php`. Uraikan mengapa hal itu terjadi,
apa dampaknya bagi pekerjaan Modul 3 dan Modul 4, dan bagaimana prosedur
pemasangan yang aman. Jelaskan pula mengapa dokumentasi paket tidak selalu
menyebutkan berkas yang akan ditimpa, serta apa yang sebaiknya dilakukan sebelum
memasang paket apa pun pada proyek yang sudah berjalan.

Jawaban Soal 2 — Menganalisis risiko pemasangan paket yang menimpa berkas proyek

Perintah `breeze:install` bekerja dengan menyalin berkas contoh ke dalam proyek.
Berkas contoh itu ditulis dengan nama yang sama seperti berkas yang sudah ada,
yaitu `routes/web.php` dan `resources/views/layouts/app.blade.php`, sehingga
proses penyalinan mengganti isi berkas lama tanpa bertanya. Perilaku ini masuk
akal dari sudut pandang paket: Breeze dirancang untuk proyek baru yang belum
memiliki rute dan layout, dan ia perlu memastikan rute dashboard serta layout
autentikasi benar-benar terpasang.

Dampaknya pada proyek ini nyata. Seluruh rute hasil Modul 3 dan Modul 4, yaitu
rute barang, kategori, laporan stok, sampah, dan pemulihan data, hilang dari
`routes/web.php`. Layout Bootstrap yang dipakai sembilan tampilan juga diganti
layout Tailwind berbasis komponen, sehingga halaman lama yang memakai
`@extends('layouts.app')` dan `@yield('isi')` tidak lagi menemukan bagian yang
dituju. Bila tidak ada cadangan, gejala yang muncul membingungkan: halaman
/barang menghasilkan galat, sedangkan halaman /login justru tampil normal.

Prosedur yang aman terdiri atas empat langkah. Pertama, cadangkan folder app,
routes, resources, database, config, dan bootstrap beserta berkas .env,
composer.json, composer.lock, dan package.json. Kedua, jalankan pemasangan pada
salinan proyek lebih dahulu bila ingin melihat berkas apa saja yang berubah.
Ketiga, setelah pemasangan, bandingkan hasilnya dengan cadangan, lalu gabungkan
kembali rute dan layout lama. Keempat, jalankan pengujian seluruh alamat lama
sebelum melanjutkan pekerjaan baru.

Dokumentasi paket jarang menyebutkan daftar berkas yang ditimpa karena daftar
itu berubah setiap versi dan bergantung pada pilihan stack. Yang didokumentasikan
biasanya hanya perintah pemasangan. Karena itu pemeriksaan berkas hasil
pemasangan menjadi tanggung jawab pemakai paket. Pada proyek yang sudah berjalan,
kebiasaan yang perlu dibangun adalah mencatat keadaan awal, memeriksa perubahan
berkas setelah pemasangan, dan menyimpan pekerjaan dalam sistem kendali versi
seperti Git agar setiap berkas yang tertimpa dapat dipulihkan.

Soal 3 — Memilih penyimpanan sesi untuk aplikasi inventaris

Sistem Inventaris Barang akan dipakai pada tiga komputer gudang yang mengakses
satu server yang sama, dan bagian keuangan meminta kemampuan menampilkan daftar
sesi aktif per pengguna agar dapat mengakhiri sesi di perangkat lain.
Bandingkan pilihan `SESSION_DRIVER` bernilai file, database, dan redis untuk
kebutuhan tersebut, lalu tentukan pilihan yang paling tepat beserta alasannya.
Sertakan penjelasan tentang apa yang hilang bila pilihan itu salah.

Jawaban Soal 3 — Memilih penyimpanan sesi untuk aplikasi inventaris

Driver file menyimpan data sesi sebagai berkas pada `storage/framework/sessions`.
Cara ini paling mudah karena tidak memerlukan persiapan apa pun, dan itulah
sebabnya menjadi nilai bawaan Laravel. Kelemahannya muncul ketika aplikasi
berjalan pada lebih dari satu server: setiap server memiliki folder sendiri,
sehingga sesi yang dibuat di server pertama tidak dikenali server kedua.
Kelemahan lain yang lebih relevan di sini adalah tidak adanya kolom user_id,
sehingga daftar sesi per pengguna tidak dapat ditampilkan tanpa membaca isi
berkas satu per satu.

Driver database menyimpan sesi pada tabel sessions dengan kolom id, user_id,
ip_address, user_agent, payload, dan last_activity. Kolom user_id itulah yang
membuat permintaan bagian keuangan dapat dipenuhi: daftar sesi aktif per
pengguna cukup diambil dengan satu kueri, dan pengakhiran sesi di perangkat lain
dapat dilakukan dengan menghapus baris milik pengguna tersebut atau memanggil
`Auth::logoutOtherDevices()`. Kelebihan lain adalah sesi bertahan meskipun
aplikasi dijalankan ulang, dan isinya dapat diperiksa langsung memakai klien
MySQL seperti pada Gambar 5.20.

Driver redis menyimpan sesi di memori sehingga pembacaan dan penulisan jauh
lebih cepat. Kecepatan itu bermanfaat pada aplikasi dengan lalu lintas tinggi,
tetapi untuk tiga komputer gudang kecepatan bukan kendala utama. Redis juga
menambah satu layanan yang harus dipasang, dijalankan, dan dipantau, serta
datanya dapat hilang bila tidak dikonfigurasi untuk bertahan. Selain itu,
memeriksa isi sesi tidak semudah membuka tabel.

Pilihan yang paling tepat untuk kebutuhan ini adalah database. Alasannya bukan
kecepatan, melainkan kecocokan dengan kebutuhan: pencatatan sesi per pengguna
sudah tersedia sebagai kolom tabel, pemeriksaan dapat dilakukan dengan alat yang
sudah dipakai sepanjang praktikum, dan tidak ada layanan tambahan yang perlu
dipelihara. Bila kelak jumlah pengguna bertambah besar dan pembacaan sesi
menjadi beban, pemindahan ke redis dapat dilakukan hanya dengan mengubah satu
nilai pada berkas .env, karena seluruh kode logout dan autentikasi tidak
bergantung pada driver yang dipakai.

Yang hilang bila pilihan ini salah cukup jelas. Dengan driver file, permintaan
bagian keuangan tidak dapat dipenuhi tanpa pekerjaan tambahan, dan bila proyek
dipindahkan ke beberapa server, pengguna akan terlempar ke halaman login secara
tidak terduga ketika permintaannya sampai ke server yang berbeda.
