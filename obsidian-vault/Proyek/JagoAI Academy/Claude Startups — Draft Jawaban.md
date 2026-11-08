---
project: jagoai
tipe: draft
status: aktif
tanggal: 2026-11-05
---

# Claude Startups — Draft Jawaban Formulir

Draf siap tempel untuk endpoint `platform.claude.com/offers/startups-application` (butuh login Console info@jagoai.dev). Per 5 Nov 2026 formulir masih tertutup ("cohort full"), jadi draf ini disimpan sampai radar 32fce33ba074 berbunyi.

Aturan pengisian: jawab ringkas Bahasa Inggris, tanpa angka karangan, tiap klaim punya sumber di catatan ini. Placeholder `[…]` wajib diisi Salman sebelum submit.

## Isi formulir per field

| Field (perkiraan nama di form) | Jawaban siap tempel | Sumber |
|---|---|---|
| First name / Last name | Salman Ridhwan / Qomarudin | user |
| Work email | info@jagoai.dev | user (akun Console tipe Organisasi, 31 Okt 2026) |
| Company name | JagoAI (product: JagoAI Academy) | vault |
| Website | https://academy.jagoai.dev | vault (live) |
| Country | Indonesia | vault |
| Company founded | 2022; product rebuilt and relaunched mid-2026 | user + git |
| Legal entity | Not yet incorporated (sole proprietorship) | user |
| Team size | 10 | user |
| Funding stage | Bootstrapped, no external funding | user |
| What are you building? | JagoAI Academy is an AI-assisted learning platform for Indonesian vocational and early-career learners. It combines cohort courses, mentor sessions, rubric-based automated grading, and certificates, so a small teaching team can run paid cohorts without hiring proportional grading staff. Live at academy.jagoai.dev with Duitku payments, learning paths, and gamification. | vault + repo |
| What traction do you have? | Relaunched mid-2026; first paid cohort live 30 Oct 2026 ("Bootcamp Web: Rancang, Rakit, Rilis", Rp15.000/30.000). 485 registered learners on the admin dashboard as of Nov 2026. One B2B partner (TPCC) for cohort delivery. | dashboard admin user (per 11-2026) |
| How are you using Claude today? | The grading client has a first-party Anthropic Messages API path (server/lib/ai/client.ts, AI_PROVIDER=anthropic): rubric-based assignment grading, learner feedback generation, and course content drafting. Path is built and tested (16/16 provider tests, 38/38 vitest regression, production build green); live traffic switched to Anthropic once the Console key is provisioned. | repo commit 13fcfb7 |
| What will you use credits for? | (1) Run real grading evaluations on live cohort submissions to calibrate rubric prompts and cost per submission, (2) serve learner-facing feedback at production volume, (3) draft course modules with Claude Code as the team scales from 10 to the next cohort. | vault |
| Claude Team seats | Dev team: Claude Code for certification pipeline and B2B course build-out. | vault |
| Anything else? | Indonesia-focused, Bahasa-first product. Pricing set for local purchasing power (Rp15.000 entry cohort), so unit cost of grading directly decides whether a cohort is viable — credits fund exactly that measurement. | vault |

## Placeholder yang masih harus diisi Salman
- Tanggal resmi brand JagoAI berdiri (draf pakai "2022, relaunch mid-2026").
- LinkedIn / media sosial resmi perusahaan atau founder (banyak form meminta).
- Konfirmasi jumlah tim 10 masih akurat per hari submit.
- Apakah perusahaan pernah menerima dana hibah/kompetisi (kalau ada, sebutkan nominal + sumber).

## Jawaban pertanyaan safety (kalau muncul saat signup)
- Nasihat hukum/medis/keuangan: tidak. Produk membahas keterampilan teknis dan karier.
- Pengguna di bawah 18: skema menyiapkan jalur parental consent; keputusan akhir kelulusan tetap lewat reviewer manusia (AI-assisted, human-in-the-loop).

Terkait: [[Claude Startups]] · [[JagoAI Academy]]
