---
project: jagoai
tipe: verifikasi
status: selesai-dengan-batasan
tanggal: 2026-12-09
---

# Verifikasi CDN Produksi 2026-12-09

Verifikasi langsung terhadap https://academy.jagoai.dev, API panel Kroombox, dan penyimpanan CDN. Bagian awal mencatat kondisi sebelum perbaikan; tindak lanjut di bawah mencatat perubahan kode dan deploy batas unggahan.

## Rilis dan autentikasi

- Rilis ACTIVE `rel_1796631350364_74qut`, commit `06d90b9129cf9dc28d2b479027fb689b5a2c1a1b`, aktif 7 Desember 2026 15:17:40 WIB.
- `/health` HTTP 200, `status:ok`, `db:true`.
- Nama konfigurasi CDN dan `PRIVATE_UPLOADS_ENCRYPTION_KEY` terisi di produksi. Nilai rahasia tidak dicetak atau disalin ke vault.
- Kunci integrasi baru diberikan pemilik lewat input terminal berbintang, divalidasi ke `/api/mcp-keys/whoami` HTTP 200 sebagai admin, lalu disimpan hanya ke `.env` lokal Jamy dengan mode 600 dan backup mode 600. Nilainya tidak masuk catatan.

## Hasil API produksi

| Pemeriksaan | Hasil |
| --- | --- |
| Unggah PNG lewat `/api/uploads/course-media` | HTTP 201, `storage:cdn` |
| Unduh PNG langsung dan lewat view CDN | HTTP 200, isi byte identik, MIME image/png |
| Unggah PDF lewat `/api/uploads/course-media` | HTTP 201, `storage:cdn` |
| Unduh PDF langsung dan lewat view CDN | HTTP 200, isi byte identik |
| Unggah PDF sekitar 1,1 MB lewat API Jamy | HTTP 400, `Ukuran file maksimal 1 MB.` |
| Unggah PDF privat lewat `/api/uploads/submission` | HTTP 201, `storage:private`, URL internal terlindungi |
| Unggah ZIP privat lewat `/api/uploads/submission` | HTTP 201, `storage:private`, URL internal terlindungi |
| Baca ulang PDF dan ZIP privat dengan autentikasi | HTTP 200, byte identik, MIME sesuai, Cache-Control private/no-store |
| Baca PDF dan ZIP privat tanpa autentikasi | HTTP 401 |
| Gambar base64 lewat `/api/discussion/upload-image` | HTTP 200, menjadi URL eksternal, hasil HTTP 200 image/png |
| Unggah course media tanpa autentikasi | HTTP 401 |
| Submission dengan isi berkas tidak diizinkan | HTTP 400, isi berkas tidak dikenali |

Link unduhan Drive langsung untuk PDF mengembalikan `application/octet-stream`, sedangkan `viewUrl` CDN mengembalikan `application/pdf`. Kedua jalur mengembalikan isi identik.

## Uji fungsi penyimpanan dari server

- Fungsi yang terpasang di produksi berhasil menyimpan serta membaca ulang PNG, PDF kecil, dan PDF 1.100.111 byte langsung ke CDN.
- Fungsi privat berhasil mengenkripsi dan mendekripsi isi. Berkas di penyimpanan berbeda dari plaintext dengan overhead 28 byte.
- Ada galat penutup pada harness awal saat mencoba menutup ekspor pool yang tidak tersedia. Galat terjadi setelah pemeriksaan dan seluruh pembersihan aset selesai. Pemeriksaan API berikutnya dan skrip pembersihan privat selesai dengan exit 0.

## Batas aplikasi dan pekerjaan tersisa

- Catatan lama bahwa nginx CDN pasti membatasi 1 MB sudah tidak cocok dengan hasil uji ini. CDN menerima 1,1 MB, tetapi API Jamy masih membatasi media dan submission 1 MB.
- Kode `server/config/env.ts`: `SUBMISSION_MAX_BYTES` tetap 1 MB, default `COURSE_MEDIA_MAX_BYTES` juga 1 MB. Tidak diubah dalam verifikasi.
- Ini membuktikan jalur penyimpanan publik, gambar base64, dan lampiran tugas privat. Belum menguji setiap formulir lewat browser, unggah video, atau alur bukti pembayaran. Tidak ada klaim bahwa seluruh UI sudah lolos E2E.
- Migrasi semua file lama dari `/uploads` belum dibuktikan selesai. Jangan menghapus folder tersebut berdasarkan hasil uji unggahan baru.

## Pembersihan

Seluruh aset yang dibuat dalam uji fungsi server dan uji API telah dihapus melalui API CDN. Pembersihan API memverifikasi metadata aset menjadi HTTP 404. Tidak membuat kursus, pendaftaran, transaksi, atau kiriman tugas baru, serta tidak mengubah akun pengguna. File audit lokal tanpa nilai kunci ada di `/tmp/jamy-cdn-api-audit.json` dengan mode 600.

## Terkait

[[JagoAI Academy]] · [[Deploy JagoAI]] · [[Panel Kroombox]]


## Tindak lanjut: maksimum operasional CDN dan UI

Pemilik meminta seluruh jenis unggahan memakai batas maksimum CDN, dan mengizinkan batas tersebut ditampilkan pada UI. Uji produksi menunjukkan batas multipart masuk 50 MiB belum berarti berkas sebesar itu bisa disimpan: unggahan 52.428.771 byte publik maupun privat berakhir HTTP 503, sementara aset CDN tetap `processing` dengan `driveId:pending`.

Uji langsung CDN berhasil menyimpan 39.317.504 byte, mengunduhnya kembali HTTP 200 dengan byte identik, lalu menghapusnya (metadata 404). Batas aplikasi disamakan ke **39.317.476 byte**, dengan cadangan 28 byte enkripsi privat. UI menyebut **37,5 MB** (37.5 MB di teks aplikasi; satuan ukuran memakai 1024). Ada cadangan 4 KiB terhadap 37,5 MiB untuk transfer penyimpanan. Ini batas operasional yang diuji, bukan klaim maksimum teoretis provider.

Unggahan media, lampiran tugas dan gambar forum di atas 8 MiB memakai respons 202 dan pemeriksaan status berkala. Status terikat pemilik; anonim mendapat 401. Satu proses unggahan besar berjalan pada satu waktu. Hasil status disimpan di memori selama 15 menit, sehingga restart mengharuskan unggah ulang. Browser dan klien MCP menunggu hasil akhir sebelum memakai URL. Batas Multer tepat pada byte maksimum dan ukuran base64 dengan padding diperbaiki. JSON parser menampung base64 sesuai batas gambar.

Validasi lokal terakhir: 611 tes pada 65 berkas lolos; pemeriksaan TypeScript lolos. Perubahan sertifikat yang sudah ada di working tree tidak disertakan ke staging produksi. Tidak ada commit atau push Git.

Pembersihan awal dalam catatan ini berlaku untuk pengujian awal. Uji batas 50 MiB meninggalkan metadata aset pending yang tidak dapat dihapus melalui API CDN (`HTTP 500`, `GAS deletion failed`); rinciannya ada di audit lokal `/tmp/jamy-owned-cleanup.json` dan `/tmp/jamy-private-pending-candidates.json`. Berkas uji memakai data dummy tanpa data pengguna.
