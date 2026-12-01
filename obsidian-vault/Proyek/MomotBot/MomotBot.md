---
project: momotbot
tipe: pengetahuan
status: aktif
tanggal: 2026-11-13
---

# MomotBot

Robot pendamping AI meja, dikembangkan Muhammad Hafizh Raharja, rekan di lingkaran
JagoAI. Basis pengetahuan resminya repo publik
`github.com/MuhammadHafizhRaharja/Knowledge-MomotBot`, diperbarui 2026-11-13.
Catatan ini merangkum isi repo tersebut dan menilai posisinya terhadap JagoAI.

## Apa itu

Perangkat fisik berbentuk wajah bulat dengan mikrofon, speaker, dan WiFi. Pengguna
berbicara, perangkat merekam, cloud mentranskripsi, meminta jawaban model, lalu
membalas dengan suara. Tiga repo membentuk sistemnya.

| Repo | Peran | Teknologi |
|---|---|---|
| ESP_VoCat | firmware perangkat | ESP32-S3 (Seeed XIAO), Arduino atau PlatformIO, C++ |
| CLOUD-COMPANION | backend akun, perangkat, OTA, penerus AI | Node.js 20 tanpa kerangka, MySQL 8, Docker |
| Ai-Companions-apis | aplikasi HP | HTML/CSS/JS + Vite, dibungkus Capacitor 7 |

## Alur data

Aplikasi mendaftarkan perangkat ke cloud, lalu mengirim SSID, sandi WiFi, deviceId,
deviceToken, dan alamat cloud ke perangkat lewat BLE sekali saja. Setelah itu perangkat
hanya bicara ke cloud. Satu giliran bicara memakai tiga rute: `POST /v1/device/stt`
(Whisper), `POST /v1/device/chat` (gaya OpenAI), `POST /v1/device/tts?fmt=ulaw&rate=8000`.
Kredensial penyedia AI hanya ada di cloud, tidak pernah di perangkat.

## Perangkat keras

Seeed XIAO ESP32S3 (8 MB flash, 8 MB PSRAM), layar bulat GC9A01 1,28 inci, mikrofon
I2S INMP441, amplifier I2S MAX98357A, MPU-6050, LiPo 1S 2000 mAh dengan BMS, pengisi
IP2312, saklar SPDT, speaker 4 sampai 8 ohm. Mic dan amplifier berbagi satu port I2S
dupleks karena XIAO hanya punya 11 pin. Amplifier disuplai dari VBAT, bukan 3V3, supaya
lonjakan arus speaker tidak memicu reset. Pemakaian 100 sampai 150 mA, jadi baterai
cukup 12 sampai 18 jam. Seluruh komponen modul rakitan, tanpa PCB custom lagi.

## Angka teknis penting

Firmware versi 3.0, ukuran build sekitar 2,50 MB atau 74 persen dari slot 3 MB.
Rekaman 16 kHz didesimasi ke 8 kHz dan dikodekan mu-law supaya setengah ukuran PCM16.
Plafon satu rekaman 5 detik. Setelan perangkat dibaca dari balasan `hello` dan NVS hanya
ditulis ulang bila `rev` naik. Model, suara, dan bahasa divalidasi katalog di server.
Pembatas laju: daftar 5 per jam per IP, masuk 20 per 15 menit per IP dan 8 per 15 menit
per email, perangkat 60 per menit per token.

## Status per 2026-11-13

| Bagian | Status |
|---|---|
| Firmware XIAO | kompilasi lolos 74 persen |
| Firmware WROOM lama | kompilasi lolos 80 persen |
| Aplikasi | build lolos, uji Playwright dengan fixture lolos |
| Cloud | `node --check` lolos, OTA diuji terpisah |
| Deploy cloud produksi | belum |
| Uji fisik XIAO (BLE, mic, speaker, baterai, OTA) | belum |
| Emosi dilaporkan firmware | belum, meter emosi di aplikasi kosong |
| Jadwal | tersimpan dan terkirim, belum dijalankan firmware |

## Celah keamanan yang diakui sebelum dijual

Belum ada lupa sandi dan verifikasi email. Pasangan BLE belum memakai kode verifikasi,
jadi siapa pun dalam jangkauan saat mode pendaftaran bisa mengikat perangkat ke akunnya.
Firmware memakai `setInsecure()` sehingga sertifikat TLS tidak diperiksa. Belum ada
pemberitahuan "ini AI" dan rujukan krisis. Pembatas laju masih di memori, perlu Redis
bila cloud berjalan di beberapa salinan.

## Penilaian terhadap JagoAI

MomotBot adalah produk terpisah dengan pemilik repo berbeda, bukan aset JagoAI. Karena
itu tidak boleh dimasukkan sebagai lini produk kedua dalam pendaftaran BSPD 2026.
Formulir BSPD menanyakan satu nama startup, satu tahap, satu besaran dana, dan deck
pitch hanya lima menit.

Titik temu yang sah dan tajam: JagoAI menilai tugas tertulis, Momot menilai latihan
lisan. Digabung, ceritanya menjadi penilaian kompetensi tulis dan lisan untuk kredensial
vokasi. Itu narasi untuk edisi berikutnya, bukan untuk 15 November.

Syarat sebelum narasi gabungan layak dibawa ke investor: cloud ter-deploy, satu unit
fisik lolos uji ujung ke ujung, satu pilot kelas nyata, dan kejelasan kepemilikan saham
antara Salman dan Hafizh.

## Sumber

Repo `Knowledge-MomotBot` berkas README, arsitektur, firmware, cloud, aplikasi,
perangkat-keras, keputusan-desain, keamanan, status, dan kontrak API. Dibaca 2026-11-13.

Terkait: [[BSPD 2026 — Draft Jawaban]] · [[JagoAI Academy]]
