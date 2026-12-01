---
project: jagoai
tipe: draft
status: aktif
tanggal: 2026-11-09
---

# Z.ai Startups — Draft Jawaban

Draf siap tempel untuk formulir `startup.z.ai` (program Z.ai Startups: kredit API GLM
hingga 1B token + volume pricing, priority rate limit, akses awal model baru).

Keadaan 2026-11-09: halaman publik terbaca, tetapi formulir terkunci di balik
**"Login to Unlock the Application"** (tombol `Login with Z.ai`). Field di bawah ini
adalah field yang diminta Salman, bukan hasil pembacaan DOM.

Aturan pengisian sama dengan [[Claude Startups — Draft Jawaban]]: Bahasa Inggris,
ringkas, tanpa angka karangan, tiap klaim punya sumber di vault.

## Jawaban gabungan (satu kotak, ±1.500 karakter)

> JagoAI is an AI-native learning and operations platform for Indonesian vocational
> learners and state-owned enterprises, live at academy.jagoai.dev. The core product,
> JagoAI Academy, runs paid cohort courses end to end: learning paths, mentor sessions,
> rubric-based automated grading with human-in-the-loop review, certificates, and local
> payments. A teaching team of 10 can operate cohorts without hiring grading staff
> proportional to enrolment. The same document-AI stack powers Aiones Boards
> (app-boards.aiones.app), which turns official BUMD annual-report PDFs into dashboards,
> and a multi-tenant area where a corporate partner (Telkom DigiUP) runs branded courses.
> Traction: 485 registered learners, first paid cohort live 30 Oct 2026, 92 assignment
> submissions through the grading pipeline. Bootstrapped, Indonesia, Bahasa-first.
>
> How Z.ai can support us: we already route agent work through GLM — our internal agent
> office benchmarks 124 models behind one gateway and GLM-5.2, GLM-5.1 and GLM-5V-turbo
> are among the seven that return usable text — and we want to move from a third-party
> aggregator to the Z.ai API directly. What we need: (1) API credits and volume pricing,
> because our entry cohort sells at Rp15.000 and the per-submission grading cost decides
> whether a cohort is viable; 9 submissions were once waiting 25 days for a human grader,
> so cheap tokens at volume is what makes a 24-hour grading promise possible. (2) GLM for
> Bahasa Indonesia learner feedback and course drafting, measured on a rubric eval set we
> can share back. (3) Vision and long-context models for assignment evidence (scans,
> photos, PPTX) and for annual reports of 19+ documents, where our current provider
> throttles us to 2 concurrent jobs. (4) Priority rate limits for deadline bursts and a
> coding plan for a small team shipping three products. (5) Early model access to
> evaluate new GLM releases before we commit production traffic.
>
> In return we can offer a Bahasa-first production case study, Indonesian eval sets, and
> direct feedback from the vocational-training and BUMD segments.

## Versi pendek (kalau ada batas karakter, ±600)

> JagoAI is an AI-native learning and operations platform for Indonesian vocational
> learners and state-owned enterprises, live at academy.jagoai.dev. JagoAI Academy runs
> paid cohorts end to end — learning paths, mentoring, rubric-based AI grading with
> human-in-the-loop review, certificates, local payments — so a team of 10 operates
> cohorts without proportional grading staff. The same document-AI stack powers Aiones
> Boards, which turns BUMD annual-report PDFs into dashboards. 485 registered learners,
> first paid cohort live 30 Oct 2026, 92 submissions graded through the pipeline.
> We already run GLM-5.2, GLM-5.1 and GLM-5V-turbo in our agent gateway and want direct
> Z.ai API access. Support needed: API credits and volume pricing (our entry cohort sells
> at Rp15.000, so grading cost per submission decides viability), GLM for Bahasa feedback
> and course drafting, vision plus long context for assignment evidence and 19-document
> annual reports, priority rate limits at deadline bursts, and early access to new models.

## Kalau formulirnya dua kotak terpisah

Kotak "brief description of your product": paragraf pertama versi gabungan.

Kotak "how Z.ai can support you": paragraf kedua dan ketiga versi gabungan, dibuka
dengan satu baris konteks:

> We are a Bahasa-first Indonesian product with a hard unit-cost constraint, and we
> already use GLM in our agent stack. Concretely:

## Sumber tiap klaim

| Klaim | Sumber |
|---|---|
| Live di academy.jagoai.dev, kursus + mentoring + sertifikat + pembayaran | [[JagoAI Academy]], [[Paket Webinar Berbayar]] |
| Grading rubrik + human-in-the-loop, ambang keyakinan 0,6 | [[JagoAI Academy]] bagian AI pemeriksa tugas |
| 485 learner terdaftar, kohort berbayar pertama 30 Okt 2026, mitra TPCC | [[Claude Startups — Draft Jawaban]] (dashboard admin 11-2026) |
| 92 kiriman tugas, 9 NEEDS_GRADING, 5 tertua 25 hari | [[JagoAI Academy]] bagian antrean penilaian live |
| Mitra Telkom DigiUP, area mitra berbasis slug | [[JagoAI Academy]] bagian multi tenant |
| Aiones Boards, dashboard dari dokumen resmi via RAG | [[Aiones Boards]] |
| RAG menolak 429, antrean maksimal 2 berjalan | [[Aiones Boards]] bagian analisis dokumen otomatis |
| KB 19 dokumen laporan tahunan Bank BJB 2025 | [[Aiones Boards]] bagian knowledge base nyata |
| 124 model terdaftar, 7 membalas, GLM-5.2/5.1/5V-turbo termasuk | [[jagoai-virtual]] bagian hasil uji gerbang |
| Tim 10, bootstrapped, brand 2022 | [[Claude Startups]] |
| Entry cohort Rp15.000 | [[Paket Webinar Berbayar]] |

## Yang harus dikonfirmasi Salman sebelum submit

- Apakah entitas yang didaftarkan JagoAI (default draf ini) atau Aiones Boards.
- Apakah angka 485 learner dan tim 10 masih akurat per hari submit.
- Apakah sudah ada kunci API Z.ai langsung. Draf menyebut "third-party aggregator"
  karena jalur GLM hari ini lewat gerbang 9router (`cbai/*`), bukan akun Z.ai.
- Batas karakter tiap kotak di formulir asli (belum terbaca, masih di balik login).

Terkait: [[JagoAI Academy]] · [[jagoai-virtual]] · [[Aiones Boards]] · [[Claude Startups — Draft Jawaban]]
