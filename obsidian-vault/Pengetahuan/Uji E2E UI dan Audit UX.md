---
project: hermes
tipe: panduan
status: aktif
tanggal: 2026-11-08
---

# Uji E2E UI dan Audit UX

Satu alur kerja untuk membuktikan alur pengguna benar-benar jalan di browser **dan** menilai tampilannya ramah atau tidak. Dipakai lintas proyek; bagian khusus proyek ada di `references/`, bukan di `SKILL.md`.

## Lokasi

- Skill: `C:\Users\USER\AppData\Local\hermes\skills\software-development\e2e-ui-ux-audit`
- Isi: `SKILL.md` (7 aturan, alur 0–7, gerbang lulus, 11 jebakan), `references/ux-rubric.md` (11 butir dinilai mata), `references/jamy-modul-1-frontend.md` (contoh penerapan), `scripts/e2e-template.mjs`, `scripts/ux-probe.mjs`, `scripts/ux-probe.page.js`
- Alias: `%LOCALAPPDATA%\hermes\skill-bundles\e2e.yaml` → `/e2e`, `ux.yaml` → `/ux`. Bundle dipakai supaya isi skill tetap satu sumber; cek dengan `hermes bundles list`

## Cara memanggil

```
/e2e uji modul 1 frontend jamy di http://localhost:3005 pakai akun uji, laporkan juga UX-nya
/ux https://academy.jagoai.dev — cek tampilan di 390 dan 1440 px, mana yang belum ramah
```

Teks setelah perintah menjadi instruksi untuk skill. Tiga hal wajib disebut: URL target, akun atau cara login, dan langkah yang harus terbukti. Kalau tidak ada, ambil dari `references/<project>.md`.

## Pakai di proyek lain

```
cp <skill>/scripts/ux-probe.mjs <skill>/scripts/ux-probe.page.js <project>/scripts/
cp <skill>/scripts/e2e-template.mjs <project>/scripts/e2e.mjs
node scripts/ux-probe.mjs http://localhost:3005/kursus/123 --out ux-artifacts --cookie "sesi=abc"
E2E_BASE=http://localhost:3005 E2E_EMAIL=... E2E_PASSWORD=*** npm run test:e2e
```

Butuh `puppeteer-core` di proyek dan Chrome/Edge yang sudah terpasang; tidak mengunduh browser baru. Skrip menolak host non-lokal kecuali `E2E_ALLOW_REMOTE=1`.

## Aturan yang menentukan hasil

1. Kalau tidak terlihat di layar, itu bukan bukti — HTTP 200 dan baris DB benar sering terjadi bersamaan dengan layar kosong atau tombol mati.
2. Tulis kontrak uji (langkah + harapan yang bisa gagal) sebelum menulis kode.
3. UX dinilai dari PNG yang benar-benar dibuka; angka probe hanya menyaring.
4. Satu akun uji ber-prefix, satu sesi login, data dibersihkan dan dihitung sebelum/sesudah.
5. Galat konsol dan request 4xx/5xx adalah kegagalan walau tampilan "kelihatan jalan".
6. Saat gagal, artefak dulu (screenshot + HTML + 200 baris log server), baru teori.
7. Jangan menyentuh produksi tanpa izin; default server lokal, port sendiri, data sementara.
8. Perbaiki penyebabnya, bukan angkanya — menaikkan skor dengan `opacity-0`/`sr-only` menipu metrik, bukan memperbaiki tampilan.

## Jebakan probe yang sudah tertanam di kode

- `oklch()` Tailwind v4 membuat rasio kontras terbaca 1:1 palsu — warna harus dikonversi dulu.
- Gambar `loading="lazy"` jangan dilaporkan rusak sebelum di-scroll.
- `innerText` kosong pada elemen ikon membuat tombol tampak "tanpa nama"; pakai `aria-label`/`title`.
- Full-page screenshot pada hero sticky menghasilkan separuh layar kosong; tangkap per viewport.
- Elemen yang seluruh kotaknya di luar layar (drawer mobile tertutup) jangan dihitung sebagai target sentuh kecil.
- Chip filter ("Selesai (0)") bisa terbaca sebagai status; batasi assertion ke wadah detail (`data-testid`).
- Panel mengambang yang terbuka saat probe membuat tangkapan mobile identik byte; tutup dulu.
- Satu port uji per sesi — dua suite di port sama saling menimpa dan menghasilkan skor palsu.

## Terkait

[[Standar UI]] · [[Konvensi Kerja]] · [[Aiones Boards]] · [[JagoAI Academy]] · [[Peta Pengetahuan]]
