

================================================================================
1.4.7  Proses Logout dan Pengelolaan Siklus Pengguna
================================================================================

a. Siklus hidup pengguna

Siklus hidup pengguna adalah rangkaian tahapan yang dilalui satu akun sejak
dibuat hingga keluar dari sistem. Pada proyek ini tahapannya sebagai berikut:

1. Registrasi. Akun dibuat dan kata sandi disimpan dalam bentuk hash.
2. Verifikasi email. Tahap opsional, aktif bila model User mengimplementasi
   `MustVerifyEmail`.
3. Login. Kredensial ditukar dengan sebuah sesi terautentikasi.
4. Sesi aktif. Pengguna membuka halaman yang dilindungi middleware `auth`.
5. Konfirmasi kata sandi. Tahap opsional sebelum membuka area sensitif.
6. Logout. Sesi diakhiri dan identitas dilepas dari peramban.
7. Pemulihan kata sandi. Tahap yang dipakai ketika pengguna lupa kata sandi.

Logout menempati posisi penutup, dan justru karena itu paling sering
diimplementasikan setengah hati. Padahal kesalahan pada tahap ini berdampak
langsung pada keamanan: sesi yang tidak dihapus di server tetap sah meskipun
peramban sudah menutup halaman.

b. Tiga langkah wajib pada proses logout

Logout pada Breeze ditangani method `destroy()` di
`AuthenticatedSessionController`. Isinya tiga baris pemanggilan, dan ketiganya
bekerja untuk tujuan berbeda.

```php
public function destroy(Request $request): RedirectResponse
{
    Auth::guard('web')->logout();

    $request->session()->invalidate();

    $request->session()->regenerateToken();

    return redirect('/');
}
```

[GAMBAR 5.19 — Panel editor kode yang menampilkan method destroy pada
AuthenticatedSessionController beserta tiga langkah logout dan pengalihan ke
halaman utama.]
Gambar 5.19 Proses Logout dan Pengelolaan Siklus Pengguna

Arti tiap langkah:

1. `Auth::guard('web')->logout()` menghapus identitas pengguna dari guard web dan
   sekaligus menghapus cookie "ingat saya" bila ada. Setelah langkah ini,
   `auth()->user()` mengembalikan null.
2. `$request->session()->invalidate()` menghapus seluruh data sesi dan
   menghasilkan ID sesi baru yang kosong. Langkah ini yang membuat ID sesi lama
   tidak dapat dipakai ulang.
3. `$request->session()->regenerateToken()` menerbitkan token CSRF baru, sehingga
   token yang tertanam pada halaman lama tidak lagi diterima.

Akibat bila salah satu dilewatkan: tanpa `logout()`, pengguna masih dikenali
sebagai pengguna yang login; tanpa `invalidate()`, ID sesi lama tetap sah dan
berpotensi dipakai ulang; tanpa `regenerateToken()`, token CSRF lama masih
berlaku pada formulir yang sudah terbuka.

c. Membuktikan sesi benar-benar terhapus di server

Proyek ini memakai `SESSION_DRIVER=database`, sehingga setiap sesi tercatat
sebagai satu baris pada tabel sessions. Keadaan tabel itu dapat diperiksa
sebelum dan sesudah logout.

```text
mysql> SELECT id, user_id, ip_address FROM sessions WHERE user_id IS NOT NULL;

mysql> POST /logout  (dari halaman dashboard)

mysql> SELECT id, user_id, ip_address FROM sessions WHERE user_id IS NOT NULL;
```

[GAMBAR 5.20 — Tangkapan layar terminal berisi dua kali kueri ke tabel sessions:
sebelum logout menampilkan satu baris dengan user_id terisi, sesudah logout
kueri yang sama tidak mengembalikan baris apa pun.]
Gambar 5.20 Proses Logout dan Pengelolaan Siklus Pengguna

Hasil itu menunjukkan bahwa logout bekerja di sisi server, bukan hanya di
peramban. Baris sesi milik pengguna hilang, sehingga cookie lama yang masih
tersimpan di peramban tidak lagi dapat dipakai untuk mengakses halaman
terlindungi.

d. Batas kemampuan tombol Back pada peramban

Berkas materi Praklabs menyatakan bahwa setelah logout halaman sebelumnya tidak
dapat dibuka lagi melalui tombol Back. Pernyataan itu perlu diluruskan karena
tidak sepenuhnya tepat, dan pengujian pada modul ini menunjukkan mengapa.

Ketika tombol Back ditekan, peramban dapat menampilkan halaman dashboard dari
cache tampilannya sendiri tanpa mengirim permintaan ke server. Halaman itu
terlihat, tetapi tidak berisi data baru dan tidak dapat dipakai: setiap tautan
atau aksi di dalamnya akan mengirim permintaan yang ditolak middleware `auth`
dengan pengalihan ke halaman login. Yang benar-benar dijamin oleh logout adalah
penolakan di sisi server, bukan pembersihan cache peramban.

Bukti penolakan itu dapat diperiksa langsung dengan permintaan HTTP biasa,
misalnya memakai curl, terhadap halaman yang dilindungi setelah logout.

```text
C:\> curl -s -o NUL -w "%{http_code} %{redirect_url}\n" http://127.0.0.1:8000/dashboard
302 http://127.0.0.1:8000/login
```

Kode 302 dengan tujuan halaman login menunjukkan permintaan ditolak. Inilah
ukuran yang dapat diandalkan, sedangkan tampilan cache pada peramban bukan bukti
bahwa sesi masih berlaku.

[GAMBAR 5.21 — Tangkapan layar halaman utama setelah logout, memperlihatkan
bilah navigasi kembali menampilkan tautan Masuk dan Daftar.]
Gambar 5.21 Proses Logout dan Pengelolaan Siklus Pengguna

e. Fitur ingat saya dan pengelolaan sesi lanjutan

Kotak centang "Ingat saya" pada halaman login mengaktifkan cookie berumur
panjang yang ditandai pada kolom `remember_token` tabel users. Memanggil
`Auth::logout()` menghapus token itu, sehingga cookie tidak dapat dipakai lagi.

Untuk kebutuhan yang lebih ketat, Laravel menyediakan
`Auth::logoutOtherDevices($kata_sandi)` yang mengakhiri sesi pengguna pada
perangkat lain tanpa mengubah kata sandi. Metode itu menuntut middleware
`AuthenticateSession` terdaftar pada grup middleware web. Fitur ini berguna
ketika pengguna mencurigai akunnya dipakai di perangkat lain, dan pada proyek
nyata biasanya disertai halaman daftar sesi aktif.

Masa berlaku sesi diatur pada berkas `.env` melalui `SESSION_LIFETIME` (dalam
menit). Nilai kecil seperti 30 menit cocok untuk aplikasi yang menangani data
keuangan, sedangkan nilai besar mempermudah pengembangan tetapi menambah risiko
bila perangkat dipakai bersama.

f. Kesalahan yang sering terjadi

1. Menghapus cookie di peramban saja tanpa memanggil `invalidate()` di server.
   Sesi tetap sah di penyimpanan server meskipun cookie sudah hilang.
2. Membuat rute logout dengan metode GET sehingga dapat dipicu tautan atau
   gambar dari situs lain.
3. Lupa menyertakan `@csrf` pada formulir logout sehingga permintaan ditolak
   dengan galat 419.
4. Menempatkan rute logout di luar grup `auth`, sehingga pengguna yang belum
   login pun dapat memicunya.
5. Menyimpulkan logout gagal hanya karena tombol Back masih menampilkan halaman
   lama, tanpa memeriksa tanggapan server terhadap permintaan baru.
