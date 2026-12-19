---
project: lintas
tipe: panduan
status: aktif
tanggal: 2026-11-27
---

# Video Remotion AISINDO

Cara membuat tiga video lomba AISINDO 2026 (3 menit, 1920×1080) dengan Remotion di laptop Omarchy. Dipakai untuk [[AquSmartPonik]], [[Ngolab Get]], dan [[AutoCashier]].

## Alur kerja yang disepakati pemilik

1. Naskah dulu, render belakangan. Jangan render video penuh sebelum naskah dan visual disetujui, render hanya saat diminta.
2. Naskah VO bercerita, santai, sedikit istilah teknis, tidak seperti laporan. Format ElevenLabs Eleven v4 dengan tag gaya dalam `[kurung siku]`, dikirim sebagai satu teks utuh.
3. Pemilik merekam VO sendiri (ElevenLabs voice Senandika atau rekaman WhatsApp), lalu VO dipotong per bagian memakai timestamp kata Whisper dan dicek ulang dengan speech recognition pada video jadi.
4. Urutan logo: AISINDO dulu, baru Telkom University.
5. Jangan mengarang angka. Fitur yang belum ada (misalnya model AI) tidak diklaim di narasi.

## Struktur dan aset

- Storyboard panitia: Opening 0–10 dtk, Masalah sampai 0:30, Produk sampai 0:50, Demo sampai 2:40, Hasil sampai 2:55, Closing sampai 3:00.
- Rekaman layar aplikasi asli dengan Playwright + Chromium sistem (`recorder/record.mjs`, CDP screencast), jauh lebih bagus daripada mock.
- Musik latar orisinal dibuat dengan kode (`scripts/make-music.py`), ducking otomatis di bawah narasi, target loudness ±-16 LUFS.
- Konektor Google Drive hanya bisa mengunduh berkas sampai 10 MB. Berkas publik yang lebih besar bisa lewat `drive.usercontent.google.com`, atau pemilik mengunduh manual ke `~/Downloads`.

## Jebakan render di laptop ini

- RAM 5 GB dan `/tmp` adalah tmpfs (memakai RAM). Render dipotong per 30 detik (`render-chunks.sh`) dengan retry, `TMPDIR` di disk, bundle sekali, concurrency 2, footage diperkecil ke 720p.
- Jalankan render terpisah dari Claude Code (`setsid`) supaya tidak ikut dihentikan saat memori menipis.
- Jangan menjalankan 15 encode ffmpeg paralel (pernah membuat sesi crash), pakai `xargs -P 4`.
- Kalau masih kurang memori, matikan container Docker proyek lain, Hermes, dan quickshell. Nyalakan lagi setelah selesai: `docker start …`, `setsid omarchy-launch-shell >/dev/null 2>&1 &`.

## Lokasi project

Sejak 2026-11-30 semua video ada di satu project `~/Projects/Video/video-remotion` (satu `node_modules`, komposisi per proyek di `src/<proyek>/`, aset di `public/<proyek>/`, hasil di `out/<proyek>/`). Video baru dibuat sebagai folder baru di sana, bukan project baru. Panduan: `video-remotion/README.md`. Video final: `~/Projects/Video/_hasil/`.

## Skill Hermes

Semua alur di atas sudah dijadikan skill Hermes `video-produk-remotion` (`~/.hermes/skills/media/video-produk-remotion/`, dibuat 2026-11-30): alur kerja lengkap, skrip teruji (`render-chunks.sh`, `stills.mjs`, `vo-words.py`, `vo-find.py`, `vo-cut.py`, `check-video.sh`, `make-music.py`), template perekam layar, dan contoh naskah Eleven v4. Skill `remotion-video` menunjuk ke skill ini untuk video landscape 3 menit.

Sejak 2026-12-02 paket skill resmi Remotion juga terpasang: 14 skill dari `remotion-dev/remotion` (`packages/skills/skills/`) di `~/.hermes/skills/media/remotion-*/`, 115 berkas. `remotion-best-practices` adalah router-nya (create, markup, studio, render, maps, elements, captions, saas, interactivity, docs, multimedia, license, upgrade). Untuk video kinetic tanpa VO, mulai dari router itu; `video-produk-remotion` tetap dipakai untuk video produk bernarasi.

## Terkait

[[AquSmartPonik]] · [[Ngolab Get]] · [[AutoCashier]] · [[ElevenLabs Suara Indonesia]] · [[Konvensi Kerja]]
