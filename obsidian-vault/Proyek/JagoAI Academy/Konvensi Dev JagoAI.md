---
project: jagoai
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Konvensi Dev JagoAI

Ringkasan aturan kerja di repo jamy. Detail prosedur ada di skill, catatan ini hanya peta dan hal yang mudah terlupa.

## Dasar

- Kode: `C:\Salman\PROJEK\JagoAISchool`
- Run: `npm run server` (port 3005). Jangan `npm run dev`.
- Oracle konvensi: skill `jagoai-school-dev` (276 entri) dan `jagoai-development`
- Penulisan course: skill `jagoai-course-authoring`

## Commit

Commit hanya file sendiri. Jangan `git add -A`, karena banyak perubahan orang lain dan artefak build di pohon kerja yang sama.

## Uji runtime (perintah sebenarnya, dari package.json)

- Alur end to end: `npm run test:e2e:cert`, `test:e2e:course`, `test:e2e:event`, `test:e2e:mentoring`, `test:e2e:b2b`, `test:e2e:finance`, `test:e2e:duitku`, `test:e2e:path`, `test:e2e:admin`, `test:e2e:fix`
- Asap cepat: `npm run smoke:api` dan `npm run smoke:notif`
- Unit: `npm run test` (vitest), tipe: `npm run lint` (tsc --noEmit)
- Beban: `npm run loadtest`
- Drift nama kolom PostgreSQL: `npm run check:column-case` (membandingkan `columnCase.generated.ts` dengan `init.ts`)
- Uji paket webinar: `node scripts/tmp-qa-paket-webinar.cjs` (butuh server dan PostgreSQL 5434)

Jangan mengarang perintah `scripts/qa-*.ts`. Nama sebenarnya ada di `package.json` dan di `scripts/`.

## Design system yang dipakai

- Kartu `rounded-3xl`, tombol, badge, dan input `rounded-xl`
- Empat warna solid: biru brand, kuning amber, hijau emerald, merah rose. Tanpa gradien.
- Breadcrumb di dalam hero card dengan latar `bg-slate-50`
- Ikon Bootstrap Icons, bukan emoji
- Modal memakai `z-[1100]`
- Preferensi desain ini juga berlaku untuk AquSmartPonik, bukan hanya jamy

## Format kuis

`answerIndex`, `passingScore`, `maxAttempts`. Detail lengkap ada di skill.

## Gerbang isi pelajaran dan paket berbayar

- Ketiga jalur yang mengirim daftar modul (`GET /api/courses`, `GET /api/courses/:id`, `GET /api/users/:id/courses`) melewati `saringModulUntuk` di `server/lib/courseContentGate.ts`. Kolom `content`, `videoUrl`, `slideUrl`, dan soal dibuang kecuali penerimanya `isStaff`, `isEnrolled`, atau modulnya bertanda `isPreview`.
- Course yang jadi anggota learning path berbayar tetap tertutup walau peserta sudah enroll ke course-nya, karena harga menempel di path (`ambilPathBerbayarUntukCourse` + `kumpulkanCourseTertahan` di `server/routes/courses/kursus.routes.ts`). Akun uji perlu baris `learning_path_enrollments` lunas, bukan hanya `course_enrollments` berstatus `ACTIVE`.
- `isPaidLocked` hanya penanda untuk tampilan, tidak pernah menahan data. Gejala kalau gerbang bekerja: kuis tanpa soal, tombol tidak bereaksi, progres tercatat tanpa materi.

## Alur selesai: ulasan, ECOL, sertifikat

- `CompletionSidebarPanel` (ulasan bintang, `EcolInline`, `CertificateEmbed`) dipasang di modul bacaan, video, dan kuis. Sejak commit `466f6c8`, `ExamPanel` juga menampilkannya sebagai lapisan penuh setelah ujian akhir lulus dan progres 100 persen.
- `CoursePlayer.tsx` melewati popup Hasil Penilaian Kuis di modul terakhir yang lulus supaya sertifikat tidak tertutup popup.

## Penulis default artikel dan modul (2026-12-09)

- Setiap kali membuat artikel (`jamy_create_article`) atau kursus/modul (`jamy_create_course`), gunakan akun/nama penulis **Salman Ridwan** (`author: "Salman Ridwan"`, `mentorName: "Salman Ridwan"`).

## Terkait

[[JagoAI Academy]] · [[Deploy JagoAI]] · [[Paket Webinar Berbayar]]
