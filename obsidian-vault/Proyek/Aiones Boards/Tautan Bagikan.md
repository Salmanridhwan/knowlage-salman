---
project: aiones
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# Tautan Bagikan

Mode akses ditentukan saat tautan dibuat, dan terkunci di dalam token. Tidak ada PIN.

## Dua mode

- Read-Only, tampilan bersih tanpa kanvas
- Bisa Edit, memakai kanvas yang sama dengan pembuat

Tautan lama berbentuk string `dash-xxx` di `kv.shareTokens`. Karena mode tidak tersimpan di bentuk lama itu, semua tautan lama selamanya Read-Only.

## Yang bisa dilakukan di mode Edit

Pindah urutan dengan drag, ubah lebar lewat strip tepi, edit, koreksi manual, gandakan, hapus. Semua disimpan lewat `PATCH /api/share/:token`.

Read-Only membalas 403 untuk setiap percobaan tulis. Setiap perubahan tercatat di audit log sebagai 'Editor Tautan Publik' dengan ringkasan jumlah tambah dan hapus.

## Catatan tampilan

Bilah panduan mode edit sudah dihapus atas permintaan saya pada 2026-10-08. Bilah pemberitahuan Read-Only tetap ada. Halaman `/share` dan `/embed` memakai footer "Dibuat dengan ApexPulse".

## Bukti di repo (terverifikasi 2026-10-28)

- Halaman `src/pages/ShareView.tsx` ada, untuk tampilan tautan
- Halaman `src/pages/AuditLogPage.tsx` ada, tempat entri 'Editor Tautan Publik' terbaca
- Komponen `src/components/ShareModal.tsx` ada, untuk membuat tautan dan memilih mode

## Terkait

[[Aiones Boards]]
