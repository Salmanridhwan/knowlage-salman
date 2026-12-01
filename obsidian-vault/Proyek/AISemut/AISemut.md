---
project: AISemut
tipe: proyek
status: aktif
tanggal: 2026-11-18
---

# AISemut

Video Reels Instagram untuk project AISemut (akun `@aisemut_`, bio "AI Semut — Gotong Royong Cerdas Bersama"). Salman kebagian membuat video life hack memakai AI.

## Lokasi dan isi

- Proyek: `C:\Salman\PROJEK\`video-remotion` (proyek `aisemut`), dibangun dengan Remotion 4.0.544, Node v24.15.0, ffmpeg 8.1.1
- Rencana fase: `C:\Salman\AI Agent\.hermes\plans\2026-11-18_085416-remotion-aisemut-reels.md`
- Caption IG: `caption-ig.md` di folder proyek. Naskah per scene ada di sana.

## Keputusan visual

- Format 1080x1920, 30 fps, H.264 + AAC
- Palet dari logo: oranye `#E2712B`, charcoal `#181C1F`, latar putih hangat, grid sirkuit tipis
- Font Plus Jakarta Sans 400/600/800
- Logo transparan hasil ekstraksi sendiri: `public/logo-aisemut.png` (412x288)

## Hasil render

| Versi | Berkas | Durasi | Isi |
|---|---|---|---|
| v1 | `out/aisemut-lifehack.mp4` | 34,0 dtk | tanpa audio |
| v2 | `out/aisemut-lifehack-v2.mp4` | 41,0 dtk | edge TTS id-ID-GadisNeural |
| v3 | `out/aisemut-lifehack-v3.mp4` | 34,5 dtk | ElevenLabs premade Liam |
| v5 | `out/aisemut-lifehack-v5.mp4` | 34,5 dtk | versi visual, teks dipangkas, 4,8 MB |
| v6 | `out/aisemut-lifehack-v6.mp4` | 34,5 dtk | v5 dengan jarak huruf judul diperbaiki, 4,8 MB |
| dark | `out/aisemut-lifehack-dark.mp4` | 34,5 dtk | gaya episode Claude Code: latar gelap, caption kata-per-kata, 9,4 MB |

Versi gelap (`AISemutLifehackDark`, folder `src/lh/`) memakai naskah, narasi, dan durasi yang sama dengan v6, hanya tampilannya yang mengikuti episode 1-3 buatan Claude Code. Caption kata-per-kata dihasilkan `scripts/whisper-captions.py` (faster-whisper).

Versi 5 tidak mengubah suara maupun durasi. Yang berubah hanya lapisan gambar: paragraf penjelasan dan kotak contoh prompt dihapus, tiap hack dapat ilustrasi sendiri dari `src/components/Visuals.tsx`. Style lama disimpan di `.cadangan-v3/`.

Cover siap unggah ada di `out/cover-hack01.png`, `cover-hack02.png`, `cover-hack03.png`, `cover-hack05.png`, `cover-cta.png` (1080x1920), versi potongan tengah 1:1 untuk grid profil ada di `out/cover-grid-*.png`.

## Alur narasi

Durasi scene mengikuti panjang narasi, bukan angka tetap. Urutannya: `scripts/vo-lines.json` (delapan kalimat) lalu `scripts/eleven-vo.mjs gen <voiceId>` yang memangkas keheningan dan menormalkan tiap baris ke -15 LUFS, lalu `scripts/timing.mjs` yang mengisi `src/audio-timing.json`, lalu render.

Perintah render:

```bash
npx remotion render src/index.ts AISemutLifehack out/aisemut-lifehack-v4.mp4 --codec=h264
```

## ElevenLabs dan suara Senandika

- Kunci API disimpan di `C:\Users\USER\AppData\Local\hermes\.env` sebagai `ELEVENLABS_API_KEY`. Nilainya tidak pernah ditulis di vault.
- Paket masih **free** (10.000 karakter per bulan, terpakai 2.008 per 2026-11-18).
- Voice yang dituju: **Senandika - Young, Confident and Clear**, `voice_id` `eESTQeTcGUli0jYysKtx`, laki-laki, bahasa Indonesia, accent standard.
- **Penghalang**: paket free menolak library voice lewat API. Respons `HTTP 402 payment_required` dengan kode `paid_plan_required`, pesan "Free users cannot use library voices via the API". Ini juga menimpa Siti, Rocky, dan Samsul yang sudah ada di akun (kategori `professional`).
- Yang tetap jalan di paket free hanya 22 voice premade bawaan, semuanya berlabel Inggris dan keluar beraksen saat membaca bahasa Indonesia.

Dua jalan keluar, keduanya belum diambil per 2026-11-18 (keputusan sementara: v3 dengan suara Liam dipakai dulu):

1. Upgrade ke paket Starter, lalu jalankan `node scripts/eleven-vo.mjs gen eESTQeTcGUli0jYysKtx`, `node scripts/timing.mjs`, render v4.
2. Login ke elevenlabs.io di browser (sesi browser Hermes belum login), generate delapan baris lewat halaman Text to Speech, unduh MP3, lalu timing dan render dikerjakan dari sini.

Catatan: kuota karakter sempat bertambah dari 1.128 ke 2.008 tanpa dijalankan dari sisi Hermes. Kemungkinan dari generate di web. Perlu diingat kalau narasi mau diregenerasi berkali-kali.

## Episode 1 baru (disetujui 2026-11-18)

Video lama v1 sampai v6 dinilai jelek oleh Salman, lalu dibuat ulang dari nol.

- Naskah: `naskah-ep1.md`. Suara Senandika direkam manual oleh Salman lewat web ElevenLabs (model v3 dengan tag emosi), satu berkas MP3 sepanjang 64,2 detik.
- Audio: `public/ep1/narasi.wav`, sudah di-loudnorm ke -14 LUFS. Waktu tiap kata diambil dengan faster-whisper base (`uv run --with faster-whisper`), teksnya ditulis ulang dari naskah di `src/ep1/timeline.ts`.
- Kode: `src/ep1/`, komposisi `AISemutEp1`. Gayanya latar gelap dengan aksen oranye, caption kata per kata menyala oranye, dan sapuan oranye di setiap pergantian scene. Hook berupa balapan bar "2 JAM vs 20 MENIT" yang sudah tampil sejak frame 0.
- Hasil: `out/aisemut-ep1-baru.mp4`, 65,2 detik, 18,6 MB.
- Render wajib memakai `--concurrency=2`, karena tanpa itu Chrome kehabisan memori.

## Episode 2

Naskah ada di `naskah-ep2.md`. Kelima hack-nya: foto papan tulis, chat dosen, AI jadi penguji, bagi tugas kelompok, dan minta tiga versi. Di hook, "juru damai" diganti "pawang grup", dan "bagian dua" dihapus atas permintaan Salman.

- Audio: `public/ep2/narasi.wav` (60 detik). Kode di `src/ep2/`, komposisi `AISemutEp2`. Caption, `TipFrame`, `Bubble`, dan `Wipe` diimpor dari `src/ep1/`.
- Hasil: `out/aisemut-ep2.mp4`, 60,8 detik, 17 MB. Status: menunggu dicek Salman.

## Episode 3

Naskah ada di `naskah-ep3.md`, segmentasi umum (versi anak kos ditolak Salman). Kelima hack-nya: foto struk untuk patungan, kode error alat rumah tangga, rencana liburan sesuai budget, pesan komplain paket, dan isi kulkas jadi resep. Direkam dengan Eleven v4, tag emosi tetap dipakai.

- Audio: `public/ep3/narasi.wav` (61,2 detik, loudnorm -14 LUFS). Kode di `src/ep3/`, komposisi `AISemutEp3`. Caption, `TipFrame`, `Bubble`, `Wipe` diimpor dari `src/ep1/`.
- Diminta "visual banget dan nampol": tiap hack punya adegan bergerak (struk dihitung per orang, mesin cuci E21 berkedip, dompet tipis lalu rencana tiga hari dengan stempel "nggak boncos", paket jatuh lalu rusak lalu chat komplain diketik, kulkas terbuka lalu tiga kartu resep).
- SFX baru buatan ffmpeg: `public/sfx/thump.wav` (hentakan bass) dan `public/sfx/ding.wav` (tanda selesai).
- Hasil: `out/aisemut-ep3.mp4`, 61,6 detik, 1848 frame, 19 MB. Status: menunggu dicek Salman.

## Yang belum ada

- Musik latar (slot `Audio` sudah disiapkan, volume bed 0,2)
- Konfirmasi tim AISemut apakah lima life hack ini sudah sesuai arahan mereka
- Versi 16:9 dan versi tanpa teks

## Terkait

- [[Serah Terima AISemut ke Claude Code]] cara melanjutkan di Claude Code
- [[Standar UI]] aturan tampilan lintas proyek
- [[Konvensi Kerja]] aturan kerja umum

## Episode 2 dan 3 versi terang, episode 4 naskah (2026-11-30, Claude Code)

- Folder proyek di Linux: `~/Projects/Video/video-remotion`, proyek `aisemut` (digabung 2026-11-30). `node_modules` bawaan Windows diganti `npm ci` (compositor `linux-x64-gnu`). `npx tsc` gagal karena shim memanggil `node.exe`, pakai `node node_modules/typescript/bin/tsc --noEmit -p .`.
- Atas permintaan pemilik, ep2 (`AISemutEp2`) dan ep3 (`AISemutEp3`) diubah ke tema terang. Ep1 tetap gelap.
- Caranya: salinan komponen bersama ep1 di `src/terang/` (sekarang `video-remotion/src/aisemut/terang/`) (`ui.tsx` palet terang dengan latar `#FBF6F0`, kunci `C.white` = warna teks `#181C1F`, `Captions.tsx`, `Tips.tsx` berisi TipFrame/Bubble, `Wipe.tsx`). Import ep2/ep3 diarahkan dari `../ep1/` ke `../terang/`. Versi gelap ep2/ep3 dicadangkan di `.cadangan-gelap-ep23/` (sekarang `video-remotion/arsip/aisemut/cadangan-gelap-ep23/`).
- Jebakan yang ketemu: di tombol CTA `...baseText` ditulis setelah `color` sehingga label tertimpa warna teks utama; ikon garis putih `S` di hook ep3, bubble chat grup gelap, hijau `#5FD39C` dan kuning suhu yang pucat di latar terang. Semua diperbaiki dan dicek lewat still.
- Dirender 2026-11-30: `video-remotion/out/aisemut/aisemut-ep2-terang.mp4` (60,8 dtk, 14 MB, -16,2 LUFS) dan `aisemut-ep3-terang.mp4` (61,6 dtk, 15 MB, -16,1 LUFS), lewat `scripts/render-chunks.sh` sekitar 4 menit per episode. Versi gelap `aisemut-ep2.mp4` dan `aisemut-ep3.mp4` tetap disimpan. Tautan cepat di `~/Projects/Video/_hasil/`.
- Naskah ep4 "5 Life Hack AI Urusan Kerja" di `naskah-ep4.md` (CV ikut lowongan, latihan wawancara dengan HRD AI, rangkuman rapat, rumus Excel bahasa biasa, pesan minta cuti/naik gaji), menunggu persetujuan dan rekaman VO pemilik. Usulan ep5 sampai 8 untuk Hermes: atur uang, jualan online, belajar skill baru, rumah dan keluarga.
- Perbaikan tumpang tindih di versi terang (2026-11-30, dicek per detik dari video jadi): ep3 orbit ikon pembuka dijadikan elips pipih (rentang y 620 sampai 1180, di antara judul dan caption), label "pas Rp134.200" menggantikan chip "AI menghitung", chip "+ merek & tipe" dipindah ke bawah mesin cuci, stempel "Nggak boncos" dan "0 belanja" dikecilkan, berlatar putih, dan dipindah ke ruang kosong, kardus hack 4 jatuh dari dalam area konten. Ep2: meter "percaya diri" hack 3 digeser turun agar tidak menimpa garis progres. Keduanya dirender ulang.
- Aturan tata letak Reels ini: header scene sampai y sekitar 610, area konten y 700 sampai 1160, caption mulai y 1200. Elemen animasi (orbit, stempel, benda jatuh) harus tetap di dalam area konten.
- Ep4 (2026-11-30): visual dibangun di `video-remotion/src/aisemut/ep4/` (komposisi `AISemutEp4`, tema terang), hook "Lamar sana-sini, nggak dibalas?", 5 hack: CV ikut lowongan, latihan HRD AI, rapat jadi rangkuman tugas, rumus Excel dari bahasa biasa, pesan minta cuti. Timing memakai alat baru `scripts/aisemut/ep-timing.py` + naskah bertanda `naskah/aisemut/ep4-narasi.txt`, sehingga VO bisa diganti tanpa mengubah scene. Sementara memakai suara panduan edge-tts; menunggu rekaman VO Senandika dari pemilik, lalu render.
- Ep4 dirender 2026-11-30 dengan VO pemilik (ElevenLabs voice "Ega JAVA", bukan Senandika, s50 sim75 v4; salinan di `public/aisemut/ep4/source/vo-ega-java.mp3`): `video-remotion/out/aisemut/aisemut-ep4.mp4`, 71,8 dtk, 16 MB, -16,4 LUFS. Ke-160 kata naskah cocok dengan rekaman, dicek per detik tanpa tumpang tindih. Karena VO lebih pelan dari suara panduan, kartu HRD dimunculkan sejak kata "wawancara" dan lembar Excel sejak "bahasa biasa" supaya tidak ada layar kosong.
- Ep4 dirombak ke gaya motion grafis atas masukan pemilik ("kurang ngehook, banyak space kosong"). Komponen baru yang bisa dipakai ulang di `video-remotion/src/aisemut/terang/fx.tsx`: `MotionBg` (bentuk melayang + cincin berputar yang berdenyut di ketukan narasi), `GhostText` (nomor hack raksasa bergaris di area bawah y ~1470), `TopTag` (pita merek di y ~300), `Burst` (ledakan radial di momen penting), `Rays` (sinar berputar), `Ring` (gauge lingkaran), `Slam` (kinetic typography kata per kata), `Trail` (jejak gerak). Hook: kawanan amplop + angka 0 merah meledak + getar layar, CV dan lowongan bertabrakan, angka 5 bergulir seperti mesin slot. Aturan: ledakan tidak boleh jatuh di atas teks atau angka, taruh di sudut atau di belakang kartu.

