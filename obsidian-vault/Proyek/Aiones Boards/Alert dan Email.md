---
project: aiones
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Alert dan Email

> **Diperbarui 2026-11-11:** fitur ambang batas dan aturan alert sudah dihapus seluruhnya (route `/api/alerts*`, `services/alerts.ts`, `AlertsModal`, tab Admin). Yang tersisa hanya mailer SMTP untuk reset password dan kotak masuk Notifikasi. Bagian di bawah tentang ambang adalah riwayat. Rincian di [[Aiones Boards]].

Kanal email memakai nodemailer dengan SMTP.

## Berkas

- `src/services/mailer.ts` untuk pengiriman
- `src/services/alerts.ts` untuk evaluasi ambang

## Variabel lingkungan

`SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASS`, `MAIL_FROM`, `ALERT_EMAIL_TO`.

Kalau kosong, sistem tetap berjalan dalam mode dalam aplikasi saja, dan `sentEmail` tidak pernah dilaporkan true. Jangan mengklaim email terkirim tanpa konfigurasi ini.

## Ambang harus jujur

Evaluasi membandingkan nilai indikator dari dokumen. Aturan bawaan NRW minimal 25, NPL minimal 5, BOR minimal 85 tidak akan menyala, karena nilai dokumen adalah 22,4 dan 2,42 dan 78,5. Untuk demo, turunkan ambang, misalnya NRW minimal 20.

## Uji

`npx tsx scripts/qa-alert-email.ts`. Skrip ini juga menguji lewat HTTP bila `API_BASE` diisi dan server hidup.

## Bukti di repo (terverifikasi 2026-10-28)

- Halaman `src/pages/AlertsPage.tsx` ada sebagai antarmuka peringatan
- Komponen `src/components/AlertsModal.tsx` ada untuk peringatan dalam aplikasi

## Terkait

[[Aiones Boards]] · [[Deploy Boards]]
