---
project: infra
tipe: panduan
status: aktif
tanggal: 2026-11-07
---

# Pulihkan Berkas Shadow Copy

Cara mengembalikan folder yang terhapus di laptop ini memakai Volume Shadow Copy Windows. Dipakai 7 November 2026 saat `C:\Salman\PROYEK` terhapus `rm -rf` dan 46.366 + 156 berkas hilang.

## Langkah yang berhasil

1. Cek daftar shadow copy: `vssadmin list shadows` (butuh PowerShell RunAs). Yang dipakai adalah yang paling baru sebelum kejadian; pada 7 Nov 2026 snapshot terbaru 10:31.
2. Jangan akses `\\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy<N>` langsung dari robocopy — gagal "Invalid Parameter #3". Buat symlink dulu:
   `cmd /c mklink /d C:\_vss5 \\?\GLOBALROOT\Device\HarddiskVolumeShadowCopy5`
3. Salin dengan robocopy, bukan copy biasa, supaya berkas titik dan `.git` ikut:
   `robocopy C:\_vss5\Salman\PROYEK D:\tujuan /E /COPY:DAT /R:1 /W:1`
   Kode keluar 1 artinya berhasil menyalin berkas (0–7 = sukses, 8 ke atas = gagal).
4. Pindahkan hasil ke lokasi asli, lalu hapus symlink `C:\_vss5` (`cmd /c rmdir C:\_vss5`).
5. Verifikasi per repo: `git status`, `git log -1`, `git fsck` — jangan percaya jumlah berkas saja.

## Yang perlu diketahui

- `node_modules` dan artefak build (`.turbo`, `.next`, `dist`, `build`) tidak perlu ikut; bangun ulang. Untuk `admin` pakai bun karena ada `admin/bun.lock`, untuk `visual` pakai npm.
- Berkas yang belum di-commit ikut kembali sebatas isi snapshot; perubahan setelah jam snapshot tetap hilang.
- Prosedur lengkap sebagai skill: `windows/pulihkan-berkas-shadow-copy`.

## Terkait

[[Konvensi Kerja]] · [[Perkakas Lokal]]
