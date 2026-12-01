---
project: infra
tipe: panduan
status: aktif
tanggal: 2026-11-22
---

# Struktur Proyek Linux

Sejak pindah ke Omarchy, semua proyek ada di `/home/salman/Projects`, dibagi empat kategori (Video ditambahkan 2026-11-30). Nama folder wajib lowercase-kebab-case, tanpa spasi, dan tidak harus sama dengan nama repo GitHub.

```
~/Projects/
  Aplikasi/      aplikasi yang dijalankan atau dikembangkan
  Game/          proyek game (Roblox)
  Video/         semua video Remotion dalam satu project
  Lainnya/       naskah, aset, ekspor, dan alat kerja
```

## Isi Aplikasi (10)

| Folder | Repo | Catatan |
| --- | --- | --- |
| `aiones-boards` | `github.com/Salmanridhwan/ApexPulse.git` | nama folder beda dari nama repo |
| `chatbot-ai-pkm` | `nathaniapelleng15/chatbot_ai_PKM.git` | Sahabat Tumbuh |
| `cloud-companion` | `MuhammadHafizhRaharja/CLOUD-COMPANION.git` | |
| `jagoai-academy` | `afdikk/JagoAISchool.git` | dulu `JagoAISchool`; branch `redesign/learner-ikut-landing` |
| `jagoai-pay` | `Salmanridhwan/jagoai-pay.git` | API 4010, console 4020 |
| `jagoai-signage` | `afdikk/JagoAISignage.git` | dulu `JagoAISignage` |
| `jagocv` | `Salmanridhwan/JagoCV---Salman.git` | dulu `JagoCV---Salman` |
| `lmspendi` | `robbihen/pemdilms.git` | nama folder beda dari nama repo |
| `sorgumcore` | tanpa git | isinya `bima_by_dey`, 11G |
| `unismiles` | `Rafiabiassyarif/Unismiles.git` | |

`Game/RobloxGames/` berisi `3d-object`, `roblox-firstgame`, `roblox-konsep`.

## Isi Lainnya

`modul-pabw` (naskah praktikum + `proyek-node`), `bumd`, `csr-tpcc-laporan`, `demo-pamjaya`, `Ebook-Gemini`, `hermes-knowledge-export`, `jagocv-export`, `signage`, dan arsip `jagoaischool-variants-2026-11-22.tar.gz`.

## Isi Video (sejak 2026-11-30)

```
~/Projects/Video/
  video-remotion/     SATU project Remotion untuk semua video (src/, public/, out/, naskah/ per proyek)
  _hasil/             tautan ke semua video final
  _referensi/         aisindongolab (repo video Ngolab lama)
```

Empat project Remotion terpisah (`Remotion-AISemut`, `Remotion-AquSmartPonik`, `Remotion-NgolabGet`, `Remotion-AutoCashier`) digabung jadi `video-remotion` dengan proyek `aisemut`, `aqusmartponik`, `ngolabget`, `autocashier`. Sampah render, `raw/` AutoCashier, draf lifehack v1 sampai v5 + dark, dan tiga `node_modules` dihapus: 7,4 GB jadi 1,7 GB. Cara kerja dan cara menambah video baru: `video-remotion/README.md` dan [[Video Remotion AISINDO]].

## Aturan yang sudah dijalankan (2026-11-22)

- Rename: `chatbot_ai_PKM` → `chatbot-ai-pkm`, `CLOUD-COMPANION` → `cloud-companion`, `JagoAISchool` → `jagoai-academy`, `JagoAISignage` → `jagoai-signage`, `JagoCV---Salman` → `jagocv`, `Unismiles` → `unismiles`, `3D Object` → `3d-object`.
- Dua worktree duplikat `JagoAISchool-hapus-pay` dan `JagoAISchool-pay-bridge` dihapus; isinya tetap ada sebagai branch `feat/pay-bridge` dan `chore/hapus-pay-hub`.
- Enam git worktree zombie yang menunjuk path Windows di-prune; setiap repo sekarang satu worktree.
- Path lama `~/Projects/Aplikasi/JagoAISchool` di berkas skill Hermes sudah diganti ke `jagoai-academy`. Kalau menemukan path itu lagi, itu sisa yang belum diperbarui.

## Cara memeriksa

```bash
ls ~/Projects/Aplikasi
for g in $(find ~/Projects -maxdepth 3 -name .git -type d); do
  d=${g%/.git}
  printf '%-45s %s\n' "$d" "$(git -C "$d" branch --show-current)"
done
git -C ~/Projects/Aplikasi/<folder> worktree list
```

## Terkait

[[PABW]] · [[JagoAI Academy]] · [[0-INDEX]]
