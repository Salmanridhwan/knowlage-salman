

================================================================================
1.4.4  Mekanisme Registrasi dan Login (Authentication Flow)
================================================================================

a. Dua pintu masuk ke dalam sistem

Ada dua jalur yang dapat dilalui pengguna untuk memperoleh sesi terautentikasi.
Jalur pertama adalah registrasi, yaitu pembuatan akun baru yang langsung diikuti
login otomatis. Jalur kedua adalah login, yaitu penukaran kredensial yang sudah
tersimpan dengan sebuah sesi baru. Keduanya berakhir di tempat yang sama, yaitu
halaman dashboard, tetapi melewati controller dan kelas permintaan yang berbeda.

Pemisahan itu terlihat pada berkas `routes/auth.php` hasil Breeze. Berkas ini
membagi rute menjadi dua kelompok berdasarkan middleware, dan pembagian itulah
yang menentukan siapa boleh membuka apa.

```php
<?php

use App\Http\Controllers\Auth\AuthenticatedSessionController;
use App\Http\Controllers\Auth\ConfirmablePasswordController;
use App\Http\Controllers\Auth\EmailVerificationNotificationController;
use App\Http\Controllers\Auth\EmailVerificationPromptController;
use App\Http\Controllers\Auth\NewPasswordController;
use App\Http\Controllers\Auth\PasswordController;
use App\Http\Controllers\Auth\PasswordResetLinkController;
use App\Http\Controllers\Auth\RegisteredUserController;
use App\Http\Controllers\Auth\VerifyEmailController;
use Illuminate\Support\Facades\Route;

Route::middleware('guest')->group(function () {
    Route::get('register', [RegisteredUserController::class, 'create'])
        ->name('register');

    Route::post('register', [RegisteredUserController::class, 'store']);

    Route::get('login', [AuthenticatedSessionController::class, 'create'])
        ->name('login');

    Route::post('login', [AuthenticatedSessionController::class, 'store']);

    Route::get('forgot-password', [PasswordResetLinkController::class, 'create'])
        ->name('password.request');

    Route::post('forgot-password', [PasswordResetLinkController::class, 'store'])
        ->name('password.email');

    Route::get('reset-password/{token}', [NewPasswordController::class, 'create'])
        ->name('password.reset');

    Route::post('reset-password', [NewPasswordController::class, 'store'])
        ->name('password.store');
});

Route::middleware('auth')->group(function () {
    Route::get('verify-email', EmailVerificationPromptController::class)
        ->name('verification.notice');

    Route::get('verify-email/{id}/{hash}', VerifyEmailController::class)
        ->middleware(['signed', 'throttle:6,1'])
        ->name('verification.verify');

    Route::post('email/verification-notification', [EmailVerificationNotificationController::class, 'store'])
        ->middleware('throttle:6,1')
        ->name('verification.send');

    Route::get('confirm-password', [ConfirmablePasswordController::class, 'show'])
        ->name('password.confirm');

    Route::post('confirm-password', [ConfirmablePasswordController::class, 'store']);

    Route::put('password', [PasswordController::class, 'update'])->name('password.update');

    Route::post('logout', [AuthenticatedSessionController::class, 'destroy'])
        ->name('logout');
});
```

Empat hal yang perlu diperhatikan dari berkas tersebut:

1. Setiap sumber daya autentikasi diwakili pasangan rute: metode GET untuk
   menampilkan formulir (`create`) dan metode POST untuk memproses data
   (`store`).
2. Grup `guest` hanya boleh dibuka pengguna yang belum login. Pengguna yang sudah
   login dan mencoba membuka /login akan dipindahkan ke halaman lain oleh
   middleware `RedirectIfAuthenticated`.
3. Grup `auth` hanya boleh dibuka pengguna yang sudah login. Inilah bentuk nyata
   proteksi sistem, dan pembahasannya dilanjutkan pada sub-bab 1.4.5.
4. Rute logout memakai metode POST, bukan GET. Alasannya dijelaskan pada
   sub-bab 1.4.7.

Berkas ini tidak dimuat sendiri oleh Laravel. Ia dipanggil dari `routes/web.php`
melalui baris `require __DIR__.'/auth.php';`. Tanpa baris itu, seluruh rute
autentikasi tidak akan terdaftar dan halaman /login akan menghasilkan galat 404.

b. Alur registrasi pengguna

Registrasi ditangani `RegisteredUserController`. Method `create()` hanya
mengembalikan tampilan formulir, sedangkan seluruh logika berada pada method
`store()`.

```php
public function store(Request $request): RedirectResponse
{
    $request->validate([
        'name' => ['required', 'string', 'max:255'],
        'email' => ['required', 'string', 'lowercase', 'email', 'max:255', 'unique:'.User::class],
        'password' => ['required', 'confirmed', Rules\Password::defaults()],
    ]);

    $user = User::create([
        'name' => $request->name,
        'email' => $request->email,
        'password' => Hash::make($request->password),
    ]);

    event(new Registered($user));

    Auth::login($user);

    return redirect(route('dashboard', absolute: false));
}
```

Urutan kerjanya sebagai berikut:

1. Validasi. Aturan `unique:'.User::class` mencegah dua akun memakai email yang
   sama, sedangkan aturan `confirmed` mewajibkan adanya isian
   `password_confirmation` yang nilainya sama dengan `password`.
2. Pembuatan pengguna. `User::create()` menyimpan baris baru, dan
   `Hash::make()` mengubah kata sandi menjadi hash bcrypt. Kata sandi asli tidak
   pernah masuk ke basis data.
3. Event `Registered`. Event ini dipicu agar fitur verifikasi email dapat
   mengirim tautan verifikasi secara otomatis bila model `User` mengimplementasi
   antarmuka `MustVerifyEmail`.
4. Login otomatis. `Auth::login($user)` membuat sesi untuk pengguna baru
   sehingga ia tidak perlu mengetik ulang kredensial.
5. Pengalihan. Pengguna dikirim ke rute bernama `dashboard`.

Langkah 5 menjadi sumber galat yang sering muncul saat praktikum. Bila rute
bernama `dashboard` belum ada, pendaftaran berhasil menyimpan data tetapi
halaman berikutnya menampilkan pesan `Route [dashboard] not defined`. Karena itu
rute dashboard dibuat pada sub-bab 1.4.6, dan urutan pengerjaan modul ini sudah
menempatkannya sebelum pengujian registrasi.

[GAMBAR 5.9 — Tangkapan layar halaman registrasi hasil Breeze yang sudah
diterjemahkan, memperlihatkan isian nama lengkap, email, kata sandi, konfirmasi
kata sandi, dan tombol Daftar.]
Gambar 5.9 Mekanisme Registrasi dan Login (Authentication Flow)

Setelah formulir dikirim dengan data yang sah, pengguna langsung masuk dan
diarahkan ke dashboard. Perhatikan nama pengguna pada bilah navigasi: data itu
diambil dari sesi yang baru dibuat, bukan dari data yang dikirim ulang oleh
peramban.

[GAMBAR 5.10 — Tangkapan layar dashboard tepat setelah registrasi berhasil,
memperlihatkan nama pengguna baru pada bilah navigasi beserta peran staf dan
tombol Keluar.]
Gambar 5.10 Mekanisme Registrasi dan Login (Authentication Flow)

c. Alur login pengguna terdaftar

Login ditangani `AuthenticatedSessionController`. Perhatikan bahwa method
`store()` hanya berisi tiga baris, karena seluruh pekerjaan berat didelegasikan
ke kelas lain.

```php
public function store(LoginRequest $request): RedirectResponse
{
    $request->authenticate();

    $request->session()->regenerate();

    return redirect()->intended(route('dashboard', absolute: false));
}
```

Tiga baris itu bermakna sebagai berikut:

1. `$request->authenticate()` menyerahkan proses verifikasi kredensial kepada
   `LoginRequest`, termasuk pemeriksaan batas percobaan login.
2. `$request->session()->regenerate()` membuat ID sesi baru. Langkah ini wajib
   dilakukan setelah login berhasil untuk mencegah session fixation: bila
   penyerang sempat menanamkan ID sesi tertentu sebelum korban login, ID itu
   tidak berlaku lagi setelah regenerasi.
3. `redirect()->intended()` mengarahkan pengguna ke alamat yang tadi ingin
   dibuka sebelum dialihkan ke halaman login. Bila tidak ada alamat tersimpan,
   pengguna dikirim ke dashboard.

Logika autentikasi sebenarnya berada pada `app/Http/Requests/Auth/LoginRequest.php`.
Kelas ini memegang tiga hal sekaligus: aturan validasi, percobaan login, dan
pembatasan jumlah percobaan.

```php
public function authenticate(): void
{
    $this->ensureIsNotRateLimited();

    if (! Auth::attempt($this->only('email', 'password'), $this->boolean('remember'))) {
        RateLimiter::hit($this->throttleKey());

        throw ValidationException::withMessages([
            'email' => trans('auth.failed'),
        ]);
    }

    RateLimiter::clear($this->throttleKey());
}

public function ensureIsNotRateLimited(): void
{
    if (! RateLimiter::tooManyAttempts($this->throttleKey(), 5)) {
        return;
    }

    event(new Lockout($this));

    $seconds = RateLimiter::availableIn($this->throttleKey());

    throw ValidationException::withMessages([
        'email' => trans('auth.throttle', [
            'seconds' => $seconds,
            'minutes' => ceil($seconds / 60),
        ]),
    ]);
}

public function throttleKey(): string
{
    return Str::transliterate(Str::lower($this->string('email')).'|'.$this->ip());
}
```

[GAMBAR 5.11 — Panel editor kode yang menampilkan isi lengkap berkas
app/Http/Requests/Auth/LoginRequest.php, dengan method rules, authenticate,
ensureIsNotRateLimited, dan throttleKey.]
Gambar 5.11 Mekanisme Registrasi dan Login (Authentication Flow)

Poin penting pada kelas tersebut:

1. `Auth::attempt()` mencocokkan email dan kata sandi terhadap tabel users.
   Argumen kedua menentukan apakah sesi login dibuat permanen (fitur ingat saya).
2. Setiap kegagalan menambah hitungan melalui `RateLimiter::hit()`, dan hitungan
   dibersihkan melalui `RateLimiter::clear()` ketika login berhasil.
3. Batas percobaan adalah lima kali. Setelah itu permintaan ditolak dengan pesan
   yang memuat sisa waktu tunggu, dan event `Lockout` dipicu agar dapat dicatat.
4. `throttleKey()` menggabungkan email dalam huruf kecil dengan alamat IP,
   sehingga pembatasan berlaku per pasangan email dan IP.
5. Pesan galat untuk email yang tidak terdaftar dan untuk kata sandi yang salah
   sengaja dibuat sama, yaitu `trans('auth.failed')`, agar halaman login tidak
   dapat dipakai menebak email mana yang terdaftar.

Batas lima percobaan itu dapat dibuktikan. Kirim kata sandi yang salah berulang
kali pada satu akun, lalu perhatikan pesan yang muncul pada percobaan keenam.

[GAMBAR 5.12 — Tangkapan layar halaman login yang menampilkan pesan pembatasan
percobaan login setelah enam kali percobaan dengan kata sandi salah.]
Gambar 5.12 Mekanisme Registrasi dan Login (Authentication Flow)

d. Perbedaan mendasar registrasi dan login

Kedua jalur terlihat mirip karena sama-sama berakhir di dashboard, tetapi
mekanismenya berbeda pada satu titik: registrasi membuat baris baru lalu memanggil
`Auth::login($user)`, sedangkan login tidak membuat baris apa pun dan memakai
`Auth::attempt()` untuk mencocokkan kredensial yang sudah ada. Perbedaan ini
penting diingat karena berpengaruh pada pengujian: registrasi menambah jumlah
baris tabel users, sedangkan login tidak.
