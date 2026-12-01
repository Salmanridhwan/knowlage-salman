---
project: AISemut
tipe: panduan
status: aktif
tanggal: 2026-11-18
folder: C:\Salman\PROJEK\`video-remotion` (proyek `aisemut`)
---

# Serah Terima AISemut ke Claude Code

Catatan ini supaya video AISemut bisa dilanjutkan di Claude Code tanpa menebak. Isinya keadaan per 2026-11-18, bukan riwayat. Alasan tiap keputusan ada di [[AISemut]].

## Keadaan saat diserahkan

- Folder: `C:\Salman\PROJEK\`video-remotion` (proyek `aisemut`). **Bukan repo git**, jadi tidak ada commit. Kalau mau versi baru, salin dulu.
- Remotion 4.0.544, Node v24.15.0, ffmpeg 8.1.1. Semua paket `remotion*` harus versi sama persis.
- Hasil terakhir: `out/aisemut-lifehack-v6.mp4`, 1080x1920, 30 fps, 34,517 detik, 1035 frame, H.264 + AAC, 4,8 MB.
- Cover PNG siap unggah: `out/cover-hack01.png`, `cover-hack02.png`, `cover-hack03.png`, `cover-hack05.png`, `cover-cta.png`, plus potongan 1:1 untuk grid `out/cover-grid-*.png`.
- Style sebelum revisi visual disimpan di `.cadangan-v3/` (`data.ts`, `HackScene.tsx`, `theme.ts`). Jangan dihapus, dipakai pembanding.
- Working tree bersih dalam arti tidak ada proses render yang tertinggal. Tidak ada dev server yang perlu dijalankan untuk render.

## Perintah

    cd "C:/Salman/PROJEK/Remotion-AISemut"
    npx tsc -p tsconfig.json --noEmit                        # cek tipe, harus bersih sebelum render
    npm run studio                                           # pratinjau interaktif di browser
    npx remotion render src/index.ts AISemutLifehack out/aisemut-lifehack-v7.mp4 --codec=h264
    npx remotion still src/index.ts AISemutLifehack out/cek.png --frame=386

Render penuh 1035 frame makan waktu sekitar 2-4 menit di laptop ini. Render pertama setelah mesin hidup bisa lebih lama karena Chrome Headless Shell.

Peta frame berguna untuk `still`: hook 0-149, hack 01 mulai 150, hack 02 mulai 316, hack 03 mulai 534, hack 04 mulai 678, hack 05 mulai 791, CTA mulai 905. Frame 220, 386, 614, 861, 995 adalah frame yang dipakai untuk cover.

## Peta berkas

    src/data.ts                     teks layar: judul pendek, chip, jenis ilustrasi (visual)
    src/Video.tsx                   urutan scene, durasi dihitung dari panjang narasi
    src/theme.ts                    palet, font, easing, SAFE (area aman)
    src/components/HackScene.tsx    satu scene hack: nomor, judul, ilustrasi, chip, progres
    src/components/Visuals.tsx      lima ilustrasi SVG/CSS: peran, ringkas, ujian, gaya, sumber
    src/components/Backdrop.tsx     latar: gradasi, grid sirkuit, angka bayangan
    src/scenes/Hook.tsx             pembuka, dua baris narasi, kata "Google" dicoret
    src/scenes/Cta.tsx              penutup: logo, tagline, ajakan follow
    scripts/vo-lines.json           delapan kalimat yang diucapkan
    scripts/eleven-vo.mjs           generator narasi ElevenLabs
    scripts/timing.mjs              ukur durasi wav -> src/audio-timing.json
    caption-ig.md                   caption, naskah per scene, contoh prompt, catatan upload

## Aturan desain yang sudah disepakati

Teks di layar maksimal sekitar delapan kata per scene: satu kalimat besar (maksimal dua baris) dan satu chip tiga kata. Penjelasan panjang sudah diucapkan narasi, jangan ditulis lagi di layar. Ini revisi utama 2026-11-18 karena versi sebelumnya dinilai terlalu banyak teks.

- Palet: oranye `#E2712B`, charcoal `#181C1F`, putih `#FFFFFF`, gradasi hangat `#FFF8F2`. Satu tambahan hijau `#2F9E6B` hanya untuk tanda valid.
- Font Plus Jakarta Sans 400/600/800 lewat `@remotion/google-fonts`.
- Area aman `SAFE = {left: 96, right: 96, top: 430, bottom: 1500}`. Di luar itu tertutup UI Reels.
- Satu kurva gerak: `cubic-bezier(0.16, 1, 0.3, 1)` dari `theme.ts`. Jangan bikin kurva baru.
- Ilustrasi dibuat dari SVG dan CSS, tanpa berkas gambar dan tanpa pustaka animasi. Pola yang dipakai: `step(frame, start, dur)` di `Visuals.tsx`.
- Judul 88 px, `letterSpacing: -1.2`, `wordSpacing: 6`. Tracking lebih rapat dari itu membuat kata terbaca menempel.

## Jebakan yang mahal kalau dilupakan

1. Setiap `interpolate` wajib `extrapolateLeft/Right: 'clamp'`. Tanpa itu render gagal di sambungan scene.
2. Berkas di `public/` hanya bisa dirujuk lewat `staticFile('...')`. Path relatif diam-diam tidak tampil.
3. Durasi scene dihitung dari `src/audio-timing.json`. Kalau wav diganti, jalankan `node scripts/timing.mjs` dulu, jangan mengubah angka frame manual.
4. Jangan menyunting MP4 hasil render. Perubahan selalu lewat `src/`, lalu render ulang.
5. `npx remotion render` pertama di sesi baru bisa memakan lebih dari 300 detik. Jalankan di latar belakang, jangan mengulang perintahnya.
6. Kalau bundel mengeluh soal esbuild, `npm install-scripts approve esbuild` lalu `npm install`.

## Suara: keadaan dan penghalangnya

Narasi yang terpasang sekarang dari ElevenLabs voice premade **Liam** (`TX3LPaxmHKxFdv7VOQHJ`), model `eleven_multilingual_v2`, stability 0,45, style 0,35. Hasilnya beraksen Inggris karena paket akun masih free.

Voice yang dituju: **Senandika**, `voice_id` `eESTQeTcGUli0jYysKtx`, laki-laki, bahasa `id`. Akun free menolak voice library lewat API dengan `HTTP 402 paid_plan_required`, jadi belum bisa dipakai. Kunci API ada di `C:\Users\USER\AppData\Local\hermes\.env` sebagai `ELEVENLABS_API_KEY`. **Jangan mencetak nilainya ke laporan, log, atau catatan.**

Kalau nanti paket sudah berbayar atau ada kunci lain:

    node scripts/eleven-vo.mjs gen eESTQeTcGUli0jYysKtx
    node scripts/timing.mjs
    npx remotion render src/index.ts AISemutLifehack out/aisemut-lifehack-v7.mp4 --codec=h264

## Yang belum selesai

1. Suara Senandika, tertahan paket ElevenLabs.
2. Musik latar masih trek bawaan `public/music/bed.wav` volume 0,55. Boleh diganti, cukup timpa berkasnya lalu render.
3. Belum ada konfirmasi dari tim AISemut apakah lima life hack ini sesuai arahan mereka.
4. Opsional: versi 16:9, versi tanpa teks untuk voice over.

## Versi gelap yang mengikuti episode 1-3

Ada komposisi `AISemutLifehackDark` di folder `src/lh/` yang meniru bahasa visual episode buatan Claude Code (latar `#0F1215`, glow oranye, nomor outline 170 px, caption 82 px sinkron suara, progres 5 segmen, wipe oranye). Naskah, narasi, dan durasinya sama dengan `AISemutLifehack`: 34,517 detik, 1035 frame.

    npx remotion render src/index.ts AISemutLifehackDark out/aisemut-lifehack-dark.mp4 --codec=h264

Isi folder itu: `ui.tsx` (primitive gaya episode, salinan dari `ep1/ui.tsx`), `props.tsx` (lima ilustrasi gelap), `Hook.tsx`, `Tips.tsx`, `Cta.tsx`, `Captions.tsx`, `timeline.ts`, `captions.json`.

Kalau berkas `public/vo/*.wav` diganti, caption harus dibuat ulang:

    uv run --with faster-whisper python scripts/whisper-captions.py

Script itu mengambil waktu per kata dari whisper dan teksnya dari `scripts/vo-lines.json`, karena whisper sering salah dengar kata Indonesia. Hasilnya `src/lh/captions.json`.

Berkas `src/ep1`, `src/ep2`, `src/ep3`, dan `src/Video.tsx` tidak diubah oleh pekerjaan ini.

## Langkah pertama yang disarankan di Claude Code

1. Baca `README.md` dan `src/data.ts`, lalu `src/components/Visuals.tsx`.
2. Jalankan `npx tsc -p tsconfig.json --noEmit` untuk memastikan titik awal bersih.
3. Jalankan `npm run studio`, lihat scene hack 02 (ilustrasi paling cepat bergerak).
4. Baru ubah satu hal, render `still` di frame tengah scene itu, lalu render penuh.

## Terkait

- [[AISemut]] catatan proyek, riwayat versi dan keputusan
- [[Konvensi Kerja]] aturan kerja umum
- [[Standar UI]] aturan tampilan lintas proyek
