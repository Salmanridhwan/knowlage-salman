---
project: infra
tipe: panduan
status: aktif
tanggal: 2026-11-04
---

# Autoclaim Qoder

Gateway buddy-proxy di WSL Ubuntu yang mengklaim 100 Credits check-in harian Qoder secara otomatis untuk semua akun yang terdaftar, sekaligus jadi endpoint OpenAI-compatible di port 8787.

## Arsitektur (per 2026-11-01)

- **Server**: `/root/buddy-proxy` di WSL Ubuntu, dijalankan systemd unit `buddy-proxy` (`Restart=always`, `enabled`, flag `--qoder`, listen `0.0.0.0:8787`). Log: `journalctl -u buddy-proxy`. Panel admin: `http://127.0.0.1:8787/ui`.
- **Auto-start Windows**: task tersembunyi `buddy-proxy-autoclaim` (pemicu: login + harian 08:55, 13:05, 19:35; `conhost --headless`, single-instance, `ExecutionTimeLimit` nol). Aksinya membuka **sesi WSL berjendela**: sebelum jam 12:00 sesi bertahan sampai 12:00; sesudah itu sesi hanya 45 menit (jaring pengaman kalau jendela pagi terlewat — laptop tidur). Lewat durasinya sesi mati sendiri → VM tertidur → RAM laptop (6 GB) lepas kembali. Catatan penting: di laptop ini WSL **membekukan VM setiap kali klien `wsl.exe` terakhir keluar** — tanpa sesi penahan, service systemd ikut mati senyap. Bonus: klaim susulan terjadi dalam hitungan detik pertama service start (tick pertama langsung klaim), jadi perintah WSL apa pun di hari itu praktis menyelesaikan klaim yang tertunda. Mau balik 24/7: hapus kondisi jam pada aksi (`while :; do sleep 300; done`). Script: `C:\Users\USER\register_buddy_task.ps1`.
- **Kunci fingerprint**: env `QODER_UMID_BIN` di unit menunjuk ke `C:\Users\USER\AppData\Local\Programs\Qoder\resources\umid\runtime-info.exe` (bawaan instal **Qoder desktop for Windows**, versi User). Tanpa fingerprint asli ini, upstream menyembunyikan item check-in (`CLAIM_BENEFIT`) untuk SEMUA akun — hanya `VIEW_DETAILS` yang terlihat. Yang dibutuhkan dari aplikasi desktop hanyalah binary-nya; **login akun di desktop tidak wajib** (bukti: salmanridhwan04 terklaim otomatis 2026-11-01 10:44 tanpa pernah login desktop).

## Cara klaim harian bekerja

- Window hadiah harian Qoder berotasi pukul 10:00 UTC+8 (09:00 WIB), id kampanye baru tiap hari.
- Loop check-in server mengecek tiap 10 menit; klaim mulai setelah jam `checkin_time` 09:30 di `/root/.buddy-proxy/settings.json` (`auto_checkin: true`). Tick pertama setiap service hidup = jendela **klaim susulan** (langsung klaim walau belum sampai jamnya) — jadi server yang nyala siang tetap menangkap jatah hari itu.
- Satu klaim mengambil **satu akun** (urutan prioritas, skip yang sudah `CLAIMED`); tick berikutnya lanjut ke akun lain. Semua akun sehat beres dalam ±40 menit.
- Riwayat klaim: `/root/buddy-proxy/logs/checkin.jsonl` (kredit per baris, provider-level).
- Gagal klaim (error/query_failed) di-retry ≤10 menit; throttle 30 menit per akun.

## Akun (8 akun global, semua region `global`)

Sumber kebenaran daftar akun adalah DB 9router, `%APPDATA%\9router\db\data.sqlite`, tabel `providerConnections` provider `qoder`. Per 2026-11-04 21:45 ada 8 akun, semuanya `isActive=1` di 9router dan semuanya termuat di buddy-proxy (prioritas 0 sampai 7).

| Akun | Prioritas | Keadaan 4 Nov 21:45 |
|---|---|---|
| salmanuyat25 | 0 | aktif, bersih, akun utama |
| salmanridhwan04 | 1 | aktif, bersih |
| salmanisal24 | 2 | aktif, bersih |
| xialaw01 | 3 | 502 ECONNRESET 21:26 (jaringan, pulih sendiri) |
| salmanisal281 | 4 | 502 ENOTFOUND `api3.qoder.sh` 21:26 (DNS sesaat) |
| salmanisal000 | 5 | aktif, bersih |
| wavesquish | 6 | aktif, bersih |
| qiulalaw | 7 | aktif, bersih, akun termuda (dibuat 4 Nov 11:42Z) |

Token akses semua akun berlaku sampai 29 Nov sampai 4 Des 2026, tidak ada yang perlu login ulang. Angka pemakaian 4 Nov: 198 permintaan, 18,5 juta token, semua status `ok`.

### Impor akun baru dari 9router

Jangan menyalin berkas kredensial secara manual. Pakai API store buddy-proxy supaya `index.json` ikut rapi dan akun lama tidak tertimpa (pencocokan lewat `account_id`, `email`, `refresh_token`):

1. Ekspor 8 akun dari DB 9router ke `%TEMP%\qoder_import.json` (kunci `accessToken`, `refreshToken`, `expiresAt`, `providerSpecificData.userId`, `providerSpecificData.machineId`).
2. Jalankan dengan venv milik service, bukan python sistem:
   `/root/buddy-proxy/.venv/bin/python3 -u /mnt/c/Users/USER/AppData/Local/Temp/qoder_importer.py`
3. Skrip itu memanggil `buddy_proxy.qoder.credentials.save_account_cred()` lalu mencetak jumlah akun. Harus jadi 8.
4. Kolom `plan` boleh kosong. Provider mengisinya sendiri dari `userType` balasan upstream pada permintaan pertama.

Tambahan akun manual (flow device): `python -m buddy_proxy.auth.login qoder --region global --no-browser`.

### Jebakan yang sudah kena

- Port 8787 bisa tetap "terikat" setelah service mati: `wslrelay` (proses Windows) masih memegang `127.0.0.1:8787` walau python WSL-nya sudah tidak ada, sehingga `curl /health` kosong dan service baru gagal `EADDRINUSE`. Cek dulu dengan `Get-NetTCPConnection -LocalPort 8787` dari Windows. Untuk verifikasi cepat, jalankan instance uji di port lain, misalnya `--port 8799`, lalu matikan lagi.
- `systemctl` di sesi `wsl -e bash -l` yang dibuat ad-hoc sering gagal dengan `Failed to connect to system scope bus`. Jangan dianggap service mati. Baca `journalctl -u buddy-proxy` atau `pgrep -af buddy_proxy`.
- `api3.qoder.sh` kadang gagal resolve sesaat (`ENOTFOUND`) dan TCP connect ke edge-nya lambat sekitar 4 detik. Bukan token rusak. Resolusi normal mengarah ke 47.236.162.133 dan 47.236.110.152.
- Kode error 403 `Billing daily count exceeded` (code 110) berarti kuota harian akun itu habis, bukan akun diblokir. Hapus dari rotasi harian saja.

## Batas channel lain

- CodeBuddy intl: musim check-in **sudah berakhir** (error upstream "签到活动未开启或已过期") — idle-nya normal.
- Qoder CN: butuh akun CN (registrasi nomor HP China), tidak dipakai.
- Trae/kimi/dll di buddy-proxy: dinonaktifkan.

## Cek kesehatan cepat

- `curl http://127.0.0.1:8787/health` → `providers.qoderintl.accounts` harus 8 email. Kalau kosong padahal `pgrep` tidak menemukan proses, berarti port ditahan `wslrelay` (lihat Jebakan).
- Verifikasi tanpa menyentuh 8787: jalankan `--host 127.0.0.1 --port 8799 --qoder` lalu `curl http://127.0.0.1:8799/health`, matikan lagi setelah selesai.
- Status akun di 9router: baca `providerConnections` (kolom `isActive`, `testStatus`, `errorCode`, `lastErrorAt`) di `%APPDATA%\9router\db\data.sqlite` dengan mode baca saja `file:...?mode=ro`.
- `systemctl is-active buddy-proxy` dari `wsl -d Ubuntu` (ingat: perintah ini sendiri yang menghidupkan VM kalau sedang tidur, dan bus systemd di sesi ad-hoc sering tidak tersedia).
- Klaim hari ini: `grep $(date +%F) /root/buddy-proxy/logs/checkin.jsonl`.
- Task: `schtasks /query /tn buddy-proxy-autoclaim /v /fo LIST`.

Pola yang terlihat 1 sampai 4 Nov: tiap hari hanya ada satu baris `已领取 100.0 Credits` plus satu baris `今日已领取`, jadi realistis satu akun per hari yang dapat item, bukan delapan. Jangan heran kalau log cuma dua baris.

## Terkait

[[Kuota cbai]] · [[Perkakas Lokal]]
