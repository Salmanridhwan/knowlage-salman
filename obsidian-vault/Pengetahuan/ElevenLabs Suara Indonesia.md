---
project: lintas-proyek
tipe: panduan
status: aktif
tanggal: 2026-11-18
---

# ElevenLabs Suara Indonesia

Catatan ini soal ElevenLabs sebagai penyedia narasi berbahasa Indonesia untuk video. Isinya yang sudah diuji langsung, bukan dugaan. Rincian proyek yang memakainya ada di [[AISemut]].

## Yang boleh dan tidak boleh di paket free

- Paket free: kuota 10.000 karakter per bulan. Per 2026-11-18 terpakai 2.008.
- Voice premade bawaan (22 buah, mis. Liam `TX3LPaxmHKxFdv7VOQHJ`, Alice, Sarah, George) bisa dipakai lewat API, tetapi semuanya berlabel bahasa Inggris sehingga keluar beraksen saat membaca teks Indonesia.
- **Library voice ditolak lewat API di paket free.** `POST /v1/text-to-speech/<voice_id>` menjawab `HTTP 402 payment_required` dengan kode `paid_plan_required` dan pesan "Free users cannot use library voices via the API". Ini berlaku untuk voice Indonesia seperti Senandika (`eESTQeTcGUli0jYysKtx`) maupun Siti (`WAotVoK2Yv2ufjocfYYs`) yang sudah masuk ke akun.
- Jalan yang terbukti: **rekam manual di web ElevenLabs** (login sendiri, generate di halaman Text to Speech), unduh MP3-nya, lalu masukkan ke proyek. Dengan cara ini narasi Senandika berbahasa Indonesia tetap didapat tanpa upgrade paket.
- Jalan lain: upgrade ke paket Starter (sekitar 5 dolar per bulan, kuota 30.000 karakter) yang membuka library voice untuk API.

## Setelan yang dipakai dan hasilnya

- Model `eleven_multilingual_v2` untuk API, `stability` 0,45, `similarity_boost` 0,75, `style` 0,35, `use_speaker_boost` true.
- Model v3 dengan tag emosi dipakai saat merekam manual di web; hasilnya lebih ekspresif untuk konten vertikal.
- Normalisasi kenyaringan: narasi ke -14 LUFS untuk video sosial, baris per baris ke -15 LUFS kalau digabung musik. Video dengan musik latar 0,55 keluar sekitar -16,9 LUFS.
- Pemangkasan keheningan awal/akhir tiap baris memakai ffmpeg `silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.05` dua arah (maju lalu `areverse`), supaya teks dan gambar sinkron.

## Musik latar

- ElevenLabs sound-generation bisa dipakai membuat musik bebas royalti. Dua potongan 22 detik di-crossfade 3 detik lalu dinormalkan ke -20 LUFS sudah cukup sebagai bed.

## Jebakan

1. Kunci API disimpan di `C:\Users\USER\AppData\Local\hermes\.env` sebagai `ELEVENLABS_API_KEY`. Jangan pernah mencetak nilainya ke laporan, log, atau catatan.
2. Sesi browser Hermes tidak otomatis login ke elevenlabs.io; rekaman manual harus dikerjakan pemilik.
3. Kuota karakter ikut terpakai saat generate di web, jadi percobaan berulang menggerus jatah bulanan.
4. Voice library yang "ada di akun" tetap kena 402 selama paketnya free; menambahkan voice tidak menolong.

## Terkait

- [[AISemut]] proyek yang memakai catatan ini
- [[Standar UI]] aturan tampilan lintas proyek
- [[Konvensi Kerja]] aturan kerja umum
