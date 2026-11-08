---
project: jagoai
tipe: status
status: aktif
tanggal: 2026-11-01
---

# Claude Startups & Kredit AI — Status Pendaftaran

## Posisi saat ini
- Program Claude Startups: kohort penuh, pendaftaran tutup sejak 13 Okt 2026.
- Waitlist resmi: info@jagoai.dev sudah berlangganan newsletter Claude Startup (2026-11-01, konfirmasi tampil di layar).
- Akun Claude Console (tipe Organisasi, info@jagoai.dev) sudah dibuat 31 Okt 2026.
- Radar pendaftaran: cron job Hermes 32fce33ba074, cek harian 09:00, bunyi hanya saat status halaman berubah. Skrip: ~/AppData/Local/hermes/scripts/claude-startups-radar.py.
- Claude Campus 2026-27 juga tutup (jendela berikutnya diperkirakan Sept 2027, pantau claude.com/programs/campus).

## Materi aplikasi (siap tempel saat dibuka)
- Profil: JagoAI, brand 2022, relaunch produk pertengahan 2026, tim 10, belum berbadan usaha, Indonesia. Live: academy.jagoai.dev. Kontak: info@jagoai.dev.
- Traction jujur: 485 user terdaftar (dashboard admin, per 11-2026), produk berbayar pertama live 30 Okt 2026 (Bootcamp Web, Rp15rb/30rb), mitra B2B: TPCC.
- Penggunaan Claude: autograding tugas berbasis rubrik + umpan balik learner + konten kursus; jalur Messages API sudah ada di repo (server/lib/ai/client.ts, AI_PROVIDER=anthropic, uji scripts/qa-anthropic-branch.ts 16/16, regresi vitest 38/38, build sukses) — belum di-commit, menunggu verifikasi pemilik.
- Benefit: kredit $1.000 untuk evaluasi grading nyata; Claude Team untuk tim dev (Claude Code) fase sertifikasi + B2B.
- Jawaban safety: tanpa nasihat hukum/medis/keuangan; peserta saat ini dewasa (jalur parental consent tersedia di skema bila nanti ada minor).

## Jalur paralel (riset 1 Nov 2026)
- **AWS Activate Founders**: $1.000 (hingga $5.000), self-funded boleh, berdiri ≤10 tahun, butuh website perusahaan berfungsi + AWS account paid tier. Claude bisa lewat Bedrock dengan kredit AWS. Proses 5–10 hari kerja. startups.aws.com — ada alur "apply dari AI agent".
- **Google for Startups Cloud**: tier Start $2.000 mensyaratkan berdiri ≤24 bulan — brand 2022 tidak lolos umur entitas. Marginal, simpan saja.
- **Claude Campus (Builder Club)**: stipend $3.600 + API credits, untuk S1; jendela 2027 belum diumumkan. Salmon memenuhi syarat sebagai mahasiswa.

## Langkah berikutnya
1. ~~Commit branch Anthropic~~ SELESAI: commit 13fcfb7 di main lokal (push masih menunggu keputusan pemilik).
2. ~~Memory store~~ SELESAI 11-01: store Hermes jadi pointer, isi penuh di [[Memori Lengkap (Pindahan)]] vault.
3. AWS Activate: **STAGED 2026-11-01**, stagedApplicationId e04f359d-689f-4a80-be65-1f1972a1ddbd. Cek 5 Nov 2026: tautan klaim masih hidup (halaman "You're almost there", tidak ada pesan kedaluwarsa). Finalisasi = buka https://startups.aws.com/credits/claim/e04f359d-689f-4a80-be65-1f1972a1ddbd?trk=credits-lp + sign-in Builder ID salmanridhwan04@gmail.com. Review 5-10 hari kerja.
4. ~~Kredit via jalur mahasiswa~~ tidak tersedia mandiri; Claude Campus jendela berikutnya dipantau (perkiraan Sept 2027).
5. Uji panggilan nyata Anthropic dari repo dilakukan setelah Console diisi saldo (ditunda pemilik).

## Cek status 5 Nov 2026
- claude.com/startups + claude.com/programs/startups: masih "cohort is now full, we're not accepting new applications". Radar 32fce33ba074 jalan 09:00, senyap = status tidak berubah.
- Endpoint form `platform.claude.com/offers/startups-application` mengalihkan ke halaman login ("Sign in or create a Console account to start your application"). Sesi Console di browser tidak aktif. Perlu Salman sign-in info@jagoai.dev untuk memastikan apakah form benar-benar menolak atau masih menerima.
- Draf jawaban per field dibuat: [[Claude Startups — Draft Jawaban]] (Bahasa Inggris, siap tempel, placeholder ditandai).

## Keputusan 5 Nov 2026: fokus Console saja
- Salman membatalkan jalur AWS Activate. stagedApplicationId e04f359d tidak dilanjutkan, tautan klaim dibiarkan kedaluwarsa.
- Fokus tunggal: akun Console info@jagoai.dev (tipe Organisasi, 31 Okt 2026) → form Claude Startups + kredit API.

## Realitas 5 Nov 2026: tidak ada yang bisa disubmit
Kohort Claude Startups penuh, tidak ada form aktif. Jalur Anthropic lain juga tertutup atau tidak memenuhi syarat:
- **Claude Campus**: pendaftaran 1–12 September, program Sept 2026–Jun 2027. Jendela berikutnya Sept 2027.
- **AI for Science** ($20k kredit): untuk peneliti yang terikat institusi riset, fokus biologi/life sciences. Bukan jalur JagoAI.
- **Kredit $100k via VC**: hanya lewat VC di jaringan partner Anthropic. JagoAI belum didanai VC.
- **Claude for Education / program lain**: tanpa jalur aplikasi kredit terbuka.

Kesimpulan: satu-satunya pekerjaan bernilai sekarang adalah memperkuat sumbu usage supaya aplikasi kohort berikutnya tidak berisi janji. Itu artinya Console harus punya saldo kecil dan repo harus benar-benar mengirim trafik ke Claude API.



Terkait: [[JagoAI Academy]] · [[Deploy JagoAI]]
