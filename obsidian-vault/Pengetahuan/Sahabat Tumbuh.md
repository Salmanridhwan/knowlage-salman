---
project: sahabat-tumbuh
tipe: panduan
status: aktif
tanggal: 2026-11-23
---

# Sahabat Tumbuh

Chatbot gizi PKK RW 15 Sukamenak. Frontend React + Vite, backend Express + MySQL, jawaban RAG lewat AIOness (KMS untuk unggah/indeks dokumen, RAG chat untuk tanya jawab). Kode di `/home/salman/Projects/Aplikasi/chatbot-ai-pkm`.

## Produksi

- URL: `https://chat-sukamenak.kolab.top`; site panel `s_1795416374538_xhgre` di akun PKM.
- Node.js satu webroot: nginx menyajikan `dist/`, `/api` diproxy ke proses PM2 port 5018. MySQL `pkm_chat_sukamen` (8 tabel). Auto-deploy aktif, SSL wildcard `kolab.top`.
- Agar hidup di panel, kode memakai path API relatif `/api` di build produksi, Express menyajikan `dist/` + fallback SPA, env membaca beberapa kandidat lokasi dan memetakan `DB_*` panel ke `MYSQL_*`, `package.json` root memuat postinstall/build/start.
- Panel selalu menjalankan `npm start` dari `package.json`; `start_command` kustom diabaikan.

## Login Google

- GSI mengirim ID token ke `POST /api/auth/google`; backend memverifikasi tanda tangan, `aud`, `email_verified`, lalu mengisi `users.google_id`.
- `origin_mismatch` di domain live berarti origin belum terdaftar di Google Cloud Console, bukan bug aplikasi. Tambahkan `https://chat-sukamenak.kolab.top` ke Authorized JavaScript origins client OAuth.
- Bukti login tuntas: baris `users.google_id` terisi di DB produksi, bukan sekadar tombol tampil.
- Tombol GSI bawaan maksimal 400×40. Jangan diskalakan: kotak Google direntangkan menutupi seluruh pill (450×50 desktop, 346×50 ponsel) lewat `.auth-google-native` (`inset: 0`, anak `opacity: 0; pointer-events: auto`), dan klik yang sudah mendarat di elemen Google tidak diteruskan lagi — penerusan klik sintetis tidak dihitung Google sebagai gestur pengguna (commit `04eebab`).
- Halaman login "berputar terus" di desktop: Cloudflare menyuntik `static.cloudflareinsights.com/beacon.min.js` (module script) dan DNS domain itu di jaringan ini (`10.254.11.34`) tidak menjawab, sehingga event `load` tertahan walau aset selesai <1 s. `index.html` memasang CSP yang hanya mengizinkan skrip sendiri + `accounts.google.com` (commit `f4af75d`).

## Knowledge base

- `docs/knowledge-stunting/` berisi 6 PDF resmi (Kemenkes PNPK 2022, Pedoman STRAKOM 2018, Buku KIA 2024, BKKBN 1000 HPK, Buku Saku Mahasiswa, WHO targets 2030), 364 halaman, 30 MB, plus `README.md`. Tidak di-commit karena besar.
- Unggah ke `ragkms.aiones.app` (berbeda dari `rag.aiones.app`), KB `kb_sukamenak`, kategori "Edukasi Stunting & Gizi", urut 01–06, tunggu terindeks sebelum uji.

## Lupa kata sandi (SMTP, 2026-12-01)

- Halaman `/lupa-sandi` mengirim kode 6 angka lewat SMTP; server membacanya dari `SMTP_HOST`, `SMTP_PORT`, `SMTP_SECURE`, `SMTP_USER`, `SMTP_PASS`, `MAIL_FROM`, `RESET_CODE_TTL_MINUTES` (bawaan 10 menit).
- Variabel ditulis ke `.env` site lewat `kroombox_update_env_variables`, lalu `kroombox_manage_site_process` action `restart`; bukti sukses = `POST /api/auth/forgot-password` membalas `200` dan baris baru di `password_reset_codes`.
- Gmail butuh App Password 16 karakter, dan password itu hanya sah untuk akun yang sedang login saat dibuat. `535-5.7.8 Username and Password not accepted` di log PM2 = `SMTP_USER`/`SMTP_PASS` tidak sepasang, bukan variabel gagal masuk.
- Port 587/465 ke `smtp.gmail.com` diblokir dari jaringan laptop; verifikasi dilakukan lewat `kroombox_get_site_logs` (`[email] …`), bukan uji `smtplib` lokal.
- Pengirim sekarang `salmanuyat25@gmail.com` (akun pribadi pemilik); kalau mau dipisah, cukup tukar `SMTP_USER`/`SMTP_PASS` — kode aplikasi tidak berubah.

## Istilah di teks (2026-12-01)

- Situs ini dipakai sebagai layanan nyata, jadi kata "demo" tidak boleh muncul: jendela percakapan = "Asisten Gizi" / "Contoh jawaban yang sudah disiapkan", jendela pemantauan = "Pemantauan Pertumbuhan Balita" / "Profil contoh" / "Data contoh".
- Syarat lulus sebelum deploy: `grep -oi demo dist/assets/*.js dist/assets/*.css dist/index.html` harus 0, lalu ulangi pada bundel live.

## Riwayat penting

- `seedDefaultAdmin()` di `backend/src/server.ts` dulu menimpa sandi admin setiap restart; sudah dihapus di commit nadin (`1c4f983`) setelah konflik di `server.ts`.
- 2026-11-23: deploy panel pertama, knowledge stunting disiapkan, tombol Google dirapikan, live port 5018.
- 2026-11-26: fitur "Lihat isi dokumen" (`3b4dd33`), login desktop diperbaiki (CSP beacon `f4af75d`, area klik GIS `04eebab`), logo 977 KB → 54 KB, live `rel_1795694480350_1n182`.
- 2026-12-01: lupa kata sandi hidup (SMTP `salmanuyat25@gmail.com`, `forgot-password` 200), kata "demo" dihapus dari seluruh teks, live `rel_1796132313068_cga4a`.

## Terkait

[[Panel Kroombox]] · [[Struktur Proyek Linux]] · [[Standar UI]]
