---
project: hermes
tipe: indeks
status: aktif
tanggal: 2026-10-28
---

# Hermes

Cermin satu arah dari memory agent ke vault. Sumbernya `C:\Users\USER\AppData\Local\hermes\memories\`, salinannya ada di folder ini.

## Isi

- [[MEMORY]] catatan kerja agent, cermin otomatis
- [[USER]] profil pengguna, cermin otomatis

## Aturan arah

Satu arah saja, Hermes ke vault. Jangan mengedit berkas cermin di sini, karena akan ditimpa pada putaran berikutnya. Perubahan memory dilakukan lewat alat memory agent, bukan dengan menyunting vault.

Kredensial disensor sebelum ditulis. Kalau ada pola kunci API, token Bearer, JWT, atau `password=` di sumber, nilainya diganti penanda dan frontmatter mencatat `disensor: ya`.

## Cara kerja pencerminan

Jadwal: cron Hermes tiap 15 menit, mode tanpa LLM. Skrip `C:\Users\USER\AppData\Local\hermes\scripts\mirror-vault-hermes.py`.

Skrip membandingkan badan isi setelah frontmatter dibuang. Kalau sama, tidak ada yang ditulis dan tidak ada keluaran. Kalau berbeda, berkas diganti lewat berkas sementara lalu di-rename, jadi tidak pernah ada cermin setengah jadi.

Menjalankan manual:

```
python "C:/Users/USER/AppData/Local/hermes/scripts/mirror-vault-hermes.py"
```

Diam berarti tidak ada perubahan. Satu baris keluaran berarti ada berkas yang diperbarui.

## Terkait

[[0-INDEX]] · [[Konvensi Kerja]] · [[Bundle Pengetahuan Hermes]]
