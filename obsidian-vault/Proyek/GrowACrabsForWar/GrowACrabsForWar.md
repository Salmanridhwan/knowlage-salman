---
project: GrowACrabsForWar
tipe: panduan
status: aktif
tanggal: 2026-10-28
---

# GrowACrabsForWar

Game Roblox idle gacha tentang kepiting untuk perang. Genre: idle clicker + gacha + arena PvE.

## Lokasi & toolchain

- Folder proyek: `C:\Salman\PROJEK\RobloxGames\firstgame` (Windows, lama). Di Linux sejak 2026-11-24: `~/Projects/Game/RobloxGames/roblox-firstgame`, dokumen desain di `~/Projects/Game/RobloxGames/roblox-konsep`
- File place (build): `rbx/firstgame.rbxlx`
- AutoSave Studio: `%LOCALAPPDATA%\Roblox\RobloxStudio\AutoSaves\firstgame_AutoRecovery_0.rbxl`
- Toolchain: Rojo 7.7.0
  - Build: `rojo build -o "firstgame.rbxlx"`
  - Serve: `rojo serve` lalu connect di Studio
- Git: repo lokal, branch `master`

## Commit terakhir

```
915053d Perbaiki 3 bug Arena Guardian: zona mati, pusat meleset, kaki tenggelam (A2)
6ebdfff Sistem 50 efek skill + mesin tempur tick 3-fase (A1 tervalidasi)
```

## Struktur src (lengkap)

```
src/
  client/
    init.client.luau          -- UI dan state client
  server/
    init.server.luau          -- bootstrap: semua remote, loop state 1 detik
    Arena.luau                -- guardian deploy/recall, tick tempur, geometri
    ArenaEvents.luau          -- siklus 4 event berulang + reward King Crab
    BossVisuals.luau          -- spawn/despawn placeholder + mesh boss
    Data.luau                 -- ProfileStore: skema profil, CRUD, HP runtime
    Feeding.luau              -- siklus makan: kepiting ambil ikan dari feeder
    Follow.luau               -- toggle follow (crab ikut pemain)
    Gacha.luau                -- hatch telur biasa + telur Volcano
    GodCrab.luau              -- event Invasi Dewa Kepiting
    GoldenCrab.luau           -- event Golden Crab + koin emas
    Kerang.luau               -- spawn/despawn kerang, anti-exploit pickup
    Packages/ProfileStore.luau
    Rebirth.luau              -- validasi syarat + eksekusi rebirth
    Tower.luau                -- climb gauntlet real-time, payout Gold + telur
    Upgrades.luau             -- upgrade kandang / feeder / recycle
    VisualHandoff.md          -- instruksi prefab Studio untuk artist (Fase 3)
    Visuals.luau              -- update visual crab (rarity aura, armor)
    VisualSetup.luau          -- setup attachment point BaseCrab
    Volcano.luau              -- event Volcano Egg: telur + kerang letusan
  shared/
    Combat.luau               -- simulasi tempur deterministik
    Config.luau               -- SUMBER TUNGGAL semua angka gameplay
    CrabAnimDefs.luau         -- definisi state animasi crab
    CrabAnimSetup.luau        -- setup AnimationController
    SkillDefs.luau            -- daftar 50 varian skill (identitas + nama tampilan)
    SkillEffects.luau         -- hook efek per varian, baca angka dari Config
    VFX.luau                  -- pemutaran VFX di client
    VisualTreatments.luau     -- palette warna per rarity
```

## Core loop

Makan ikan -> naik level -> kirim ke Tower (Gold + telur tiap 10 lantai) ->
Arena (guardian menyerang musuh, kumpulkan kerang, deposit ke RecycleMachine -> Gold) ->
Gacha (hatch telur -> kepiting baru dengan rarity + skill) ->
Rebirth (reset level, bonus Gold & Ikan permanen bertumpuk) -> ulang.

## Kepiting (Config.Crab)

Level maks: 150. Stat dasar level 1:

- HP: 63, ATK: 8, SPD: 1 hit/detik
- Growth per level: HP x1.05, ATK x1.05, SPD x1.005, DEF x1.025, POWER x1.025
- DEF di-seed dari ATK di level 10 (DefSeedLevel=10). DEF dasar = ATK x 1.05^9 = sekitar 12.41
- 1 poin stat roll = +1% ke base value (Config.PointToStatPct = 0.01)
- Mana maks: 20, regen: 4/detik, cooldown skill = 5 detik
- Regen HP: 10%/detik di LUAR arena; 0 di DALAM arena
- 1 ikan = 1 EXP
- EXP untuk naik dari level L: 2.5*L^2 + 2.5*L + 15
  (L1=20, L2=30, L3=45, L4=65, L10=290, L50=6390, L100=25265)

## Formula combat

damage = ATK^1.5 / DEF

Model rasio: tidak pecah di angka besar, memperkuat efek selisih level.
Hits-to-kill duel seri harus konsisten di semua level (toleransi 5%); ada assert di Config.
Ambang sustain (SustainCapPctPerSec = 0.025): sustain di atas 2.5% maxHP/detik = crab tidak bisa mati.

## Jalur (EggType) dan Skill

5 jalur: Berserker, Tank, Assassin, Paladin, Warrior

50 varian skill (5 jalur x 5 skill x 2 varian A/B):

Berserker: Frenzy A/B, Bloodthirst A/B, RecklessAssault A/B, Whirlwind A/B, LastStand A/B
Tank:      Fortress A/B, Retaliate A/B, SecondWind A/B, Unmovable A/B, GuardiansResolve A/B
Assassin:  Execute A/B, FirstStrike A/B, ShadowStep A/B, Venom A/B, DeathMark A/B
Paladin:   LayOnHands A/B, HolyShield A/B, BlessedConstitution A/B, Judgment A/B, GuardianAngel A/B
Warrior:   BattleInstinct A/B, WeaponMastery A/B, IronWill A/B, RallyCry A/B, Grit A/B

Nama tampilan (dari SkillDefs.luau):
- Frenzy A: Berserk Peak, B: Steady Rage
- Bloodthirst A: Vampiric Strikes, B: Feast
- RecklessAssault A: All In, B: Berserkers Gambit
- Whirlwind A: Blade Storm, B: Endless Fury
- LastStand A: Undying Rage, B: Guardian Spirit
- Fortress A: Iron Skin, B: Bulwark
- Retaliate A: Thorns, B: Counterstrike
- SecondWind A: Regenerating Shell, B: Adrenaline Surge
- Unmovable A: Steadfast, B: Juggernaut
- GuardiansResolve A: Stone Wall, B: Last Bastion
- Execute A: Coup de Grace, B: Predators Instinct
- FirstStrike A: Ambush, B: Opening Gambit
- ShadowStep A: Blink Strike, B: Fleetfooted
- Venom A: Toxic Blade, B: Paralytic Toxin
- DeathMark A: Marked for Death, B: Silent Assassin
- LayOnHands A: Divine Mercy, B: Sacred Vow
- HolyShield A: Aegis, B: Radiant Barrier
- BlessedConstitution A: Sanctuary, B: Eternal Vigil
- GuardianAngel A: Divine Intervention, B: (ada angka)

GuardianAngel_A tidak punya angka di Config (efek "heal penuh sekali per fight", tidak ada angka kalibrasi).
Urutan indeks SkillDefs.ByJalur menentukan hasil roll gacha; jangan sisipkan di tengah.

## Rarity (10 tier)

Common, Uncommon, Rare, Epic, Legendary, Mythic, Divine, Celestial, God, Secret

StatCap dan SellValue:
- Common: cap 8, sell 500 Gold
- Uncommon: cap 12, sell 834
- Rare: cap 17, sell 1391
- Epic: cap 22, sell 2321
- Legendary: cap 25, sell 3871
- Mythic: cap 28, sell 6458
- Divine: cap 30, sell 10772
- Celestial: cap 32, sell 17969
- God: cap 35, sell 29974
- Secret: cap 40, sell 50000

Drop rate tiap jenis telur berbeda; semua harus tepat 100% (assert di Config saat muat).

## Kandang & Feeder

Kandang maks level 5. Tiap level = 1 slot feeder aktif.

Feeder (maks level 50):
- Produksi: linear L1=1 ikan/detik .. L50=110 ikan/detik
- Kapasitas = rate x waktu-penuh (KUADRATIK, bukan linear)
  L1: 1 x 10 = 10; L50: 110 x 60 = 6600
- Waktu penuh: linear L1=10 detik .. L50=60 detik
- Biaya upgrade: geometris ~24.44%/level, L1=200 .. L50=9jt
- Harga beli pertama: 400 Gold

Siklus makan:
- Crab habiskan stok 1 slot dalam 1 detik (SecondsPerSlot=1)
- Istirahat 4 detik setelah semua slot habis (RestSeconds=4)
- Feeder tidak boleh overflow di level manapun (assert loop di Config)

Recycle (maks level 20):
- Multiplier: geometris ~38.69%/level, L1=1.0x .. L20=500x
- Biaya upgrade L2=100, growth 50%/level
- Syarat tower: L2=tower2, L20=tower40 (linear interpolasi)
- Harga beli pertama: 4 Gold

Gold awal pemain baru: 500.

## Tower (gauntlet murni)

- Climb berjalan REAL-TIME di coroutine, bukan seketika
  Overhead ~10 detik/lantai dari data nyata (tower 47 total ~10 menit, tempur murni ~2.13 menit)
  Menyelesaikan seketika merusak ekonomi rebirth
- Musuh level N: level N+1 (N<=10), N+2 (N>10)
- Gold per lantai: geometris x1.2444 dari L1=30
- Telur tiap 10 lantai, jenis acak rata 20%/jalur (GDD belum tentukan distribusinya)
- TIDAK ADA heal antar lantai: HP terbawa terus
- Biaya resume dari lantai F: 50% dari total Gold lantai 1..(F-1)
  Setel Tower.ResumeCostPct (=0.50) saat playtest
- Hasil tiap lantai: Combat.simulate di server; client tidak pernah kirim "saya menang"

## Rebirth

Syarat tower: rebirth ke-1 = lantai 25, slope 0.101852/rebirth (rebirth ke-217 = lantai 47).

Bonus per rebirth (additive, naik tiap rebirth):
- Gold base 0.075477%, Ikan base 0.070477%, increment 4.388e-5 per rebirth

Kumulatif setelah n rebirth (deret aritmetika):
- Gold @217 = 17.407%, Ikan @217 = 16.322% (ada assert, tidak boleh meleset)

Target maks: 1000 rebirth.

## Arena

Tiga aturan inti:
1. TIDAK ADA REGEN di dalam arena. Kepiting babak belur bisa kalah dari yang masih penuh.
2. HP pemain FLAT 100, tidak terpengaruh level/rebirth. Damage ke pemain = ATK mentah tanpa DEF.
3. KENA PUKUL = KERANG JATUH, terlepas HP habis atau tidak.

Geometri (diukur dari workspace 2026-08-24):
- Pusat: CenterX=3.90, CenterZ=-8.25 (lama 0,0 meleset 9.13 studs)
- Lantai Y: FloorY=15.972 (lama 15.5; kaki tenggelam 0.472 studs)
- Radius aman: 36.0 studs (terukur 37.5 dikurangi margin 1.5)
- AttackRange: 5.0 studs
- ArriveEpsilon: 0.35 studs (hanya meredam getaran; TIDAK ikut gerbang serang)
- BaseMoveSpeed: 10 studs/detik (pemain 16; level rendah bisa kabur)
- Max guardian: 8, GuardianTickSeconds: 0.1, KoLingerSeconds: 1.0

Prioritas serangan guardian:
1. Kepiting musuh terdekat (seluruh radius arena, tanpa batas jarak deteksi)
2. Pemain musuh yang di dalam arena dan HP > 0
Guardian tidak pernah menyerang pemiliknya sendiri.

Deploy guardian:
- Syarat: crab di kandang, tidak climbing tower, arena tidak penuh
- HP masuk = HP saat deploy; ditolak kalau HP < 1

Kerang:
- Distribusi MERATA 25% tiap jenis (kalibrasi rata-rata $50/kerang):
  Bronze=$20, Silver=$30, Gold=$50, Diamond=$100
- Coin Golden Crab: $2000, Volcano: $1000
- Spawn tiap 2 detik, despawn 10 detik kalau tidak diambil, radius ambil 5 studs
- Posisi dipegang server (3 lapis anti-exploit: posisi server, validasi jarak, rate limit kecepatan 50 studs/detik)
- Deposit otomatis ke RecycleMachine terdekat radius 10 studs, scan tiap 0.5 detik
- B6: bisa banyak mesin (folder RecycleMachines), deposit ke yang terdekat

## Siklus event arena

Urutan tetap (total satu putaran 50 menit):
KingCrab 3m -> cd 10m -> GoldenCrab 3m -> cd 10m -> VolcanoEgg 2m -> cd 10m -> GodCrab 2m -> cd 10m -> ulang.
Server baru mulai dengan cooldown 10 menit dulu.

King Crab (3 menit):
- DEF=100, ATK=500, AttackInterval=2.5 detik. Formula combat biasa (level tinggi diuntungkan).
- Reward berdasar kumulatif damage, tier TERTINGGI yang tercapai:
  5k dmg: $5000 + Gold 5m + 1 telur
  25k dmg: $7500 + Fish 7m + 2 telur
  50k dmg: $10000 + Gold 10m + 3 telur
  100k dmg: $15000 + Fish 12m + 4 telur
  250k dmg: $20000 + Both 10m + 5 telur
  1M dmg: $25000 + Both 12m + 6 telur
  5M dmg: $30000 + Both 15m + 10 telur
- Boost disimpan sebagai timestamp kedaluwarsa di profil (menembus rebirth). Aktif = 2x Gold/Fish.

Golden Crab (3 menit):
- Tidak menyerang balik. Lari saat kena hit (speed boost 1.5x selama 1 detik, tidak menumpuk).
- 1 hit = 1 koin emas jatuh ($2000), magnet radius 5 studs, expired 30 detik.
- Reward akhir: pemain damage terbanyak dapat bonus = damage x 1.5 dalam Gold.

Volcano Egg (2 menit):
- Telur di tengah arena; pemain terdekat radius 5 studs otomatis memegang.
- Telur jatuh kalau: kena letusan, keluar arena, karakter mati.
- Kerang Volcano ($1000) spawn tiap 2 detik; tiap spawn memicu letusan radius 10 studs.
- Letusan: lempar pemain velocity Y=40 + jatuhkan item bawaan.
- Pemegang telur saat event selesai dapat 1 VolcanoEgg di Inventory.SpecialItems.
- Hatch lewat RequestHatchVolcano; crab hasil hatch dapat Mutation Volcano.
  Mutation Volcano: burn 5%/detik selama 3 detik per hit.

God Crab / Invasi Dewa Kepiting (2 menit):
- Siklus 20 detik: 15 detik berkeliling, 5 detik pemberkatan.
- Di akhir fase 15 detik: guardian yang sedang di arena diberkati.
- Blessing: tambah poin ke stat acak yang belum cap (BlessingPoints[rarity]):
  Common=3, Uncommon=4, Rare/Epic/Legendary/Mythic=5, Divine/Celestial/God=6, Secret=8
- Satu-satunya cara menaikkan stat bawaan setelah hatch. Tercatat di crab.BlessingHistory.
- Debuff setelah diberkati: level efektif -50% selama 30 detik (BlessDebuffUntil).
- Maks 4 pemberkatan per event. Kalau semua stat sudah cap: tidak berhasil.

## Data & persistensi

ProfileStore store key: "PlayerData_v1". SchemaVersion=1.
Naikkan SchemaVersion + tambah fungsi migrasi kalau bentuk data berubah setelah rilis.

Tiga penyimpangan desain yang disengaja (dicatat di Data.luau):
1. TempatIkan[i] simpan Fish + LastTick (bukan cuma Level) untuk produksi offline.
2. State lokasi crab TIDAK disimpan, direset ke Kandang tiap join (cegah stuck state).
3. Boost disimpan sebagai timestamp kedaluwarsa os.time(), bukan sisa detik (akurat walau relog).

Template profil (field utama):
- Meta: LastLogin, TotalPlaytime, SchemaVersion, CrabIdCounter
- Currency: Gold (awal 500)
- Rebirth: Count, CumulativeGoldBonusPct, CumulativeIkanBonusPct
- Kandang: Level
- TempatIkan: array 5 slot {Level, Fish, LastTick}
- Recycle: Level
- Tower: CurrentFloor, HighestFloorReached
- CrabRoster: {[id]: crab}
- Inventory: UnhatchedEggs{[eggType]:n}, SpecialItems{VolcanoEgg:n}
- Boosts: GoldUntil, FishUntil (timestamp os.time)

HP crab: disimpan sebagai pecahan 0..1, tidak dipersistenkan.
Crab awal pemain baru: 1 Warrior Common, StatRolls HP/ATK/SPD/DEF=4, PowerRoll=4, Level=1.

## Remote events

14 remote + StateUpdate + DebugCommand (Studio only):
RequestFeed, RequestTowerClimb, RequestRebirth, RequestHatchEgg, RequestSellCrab,
RequestSwitchCrab, RequestUpgradeKandang, RequestUpgradeFeeder, RequestUpgradeRecycle,
RequestDeployArena, RequestCollectKerang, RequestKingCrabAttack, RequestFollow,
RequestHatchVolcano, StateUpdate (server->client tiap 1 detik).

DebugCommand HANYA dibuat saat RunService:IsStudio() di server.
Kalau ter-publish = exploit siap pakai. Perintah: GiveGold, GiveEggs, SetLevel, SetTowerBest,
StartGoldenCrab, StartVolcanoEgg, StartGodCrab, GiveVolcanoEgg, SellFirstNonActive, SwitchToSecond.

## Visual asset yang masih perlu dibuat (Fase 3)

Semua path case-sensitive karena FindFirstChild.

ReplicatedStorage.ArmorSets/<Jalur>: 5 folder (Berserker/Tank/Assassin/Paladin/Warrior)
  Tiap folder: MeshPart dengan atribut AttachTo ("ShellTop"/"ClawLeft"/"ClawRight")

ReplicatedStorage.VisualFX/<rarity>: 10 folder rarity
  Tiap folder: ParticleEmitter (AuraEmitter) + PointLight (AuraLight)
  Warna sesuai palette di shared/VisualTreatments.luau

ReplicatedStorage.VFX/<EffectName>:
  Prototype wajib: HitImpact, Skill_Activate, CriticalHit, LevelUp,
    Pickup_Common, Pickup_Silver, Pickup_Gold, Pickup_Diamond
  Fase 3: BurnDoT, Poison, ShieldBreak, Heal, DeathExplosion, Rebirth,
    Hatch_Common, Hatch_Rare, Hatch_Epic, Hatch_Legendary, Blessing, BoostIndicator, LavaFragment

Boss mesh:
  workspace.Bosses.KingCrab: 8-12 studs, Idle/Attack/Roar/Hit/Death, telegraph area serangan wajib
  workspace.Bosses.GoldenCrab: 5-6 studs, Idle/Run/Hit, koin emas spawn saat hit
  workspace.Bosses.GodCrab: 15-20 studs, Descend/Hover/Grab/Bless/Ascend, VFX ilahi

Attachment points wajib di BaseCrab: ShellTop, ClawLeft, ClawRight, Head, BodyCenter, TrailPoint
Semua mesh: MeshPart (bukan Union). Armor di-weld ke attachment point.
Boss saat ini: bola Neon placeholder. Ganti spawnVisual di ArenaEvents; logika tidak perlu disentuh.

## Jebakan yang sudah ditemukan dan diperbaiki

Bug zona mati (A2, 2026-08-24):
  Dulu ArriveEpsilon menjadi gerbang gerak DAN AttackRange gerbang serang.
  Celah 0.348 studs: crab tidak bergerak (sisa < EPS) DAN tidak menyerang (di luar range).
  Terbukti: dua guardian mematung 5.24 studs, 120 detik, 0 pukulan.
  Fix: SATU ambang AttackRange memutuskan keduanya. ArriveEpsilon hanya snap langkah terakhir.
  Assert: Config.Arena.AttackRange harus > Config.Arena.ArriveEpsilon.

Pusat arena meleset (A2):
  Nilai lama (0,0) meleset 9.13 studs. Dinding ditembus di 8 dari 36 arah.
  Fix: diukur ulang dengan GetPartBoundsInBox (bukan raycast; sinar tipis lolos di celah).

Kaki crab tenggelam (A2):
  FloorY 15.5 + pivot BaseCrab 0.972 di atas alas = kaki tenggelam 0.472 studs.
  Fix: FloorY = 15.972.

Kapasitas feeder dianggap linear:
  Kapasitas = rate x waktu-penuh; keduanya linear level, hasilnya KUADRATIK.
  Linear 10..6600 meleset 73% di level 25 (3238 vs 1876 yang benar).

Bonus rebirth kehilangan komponen kenaikan:
  Tanpa increment 4.388e-5/rebirth, kumulatif @217 = 16.38% bukan 17.407%.
  Assert di Config menangkap ini kalau angka diubah.

DebugCommand ter-publish = exploit:
  RemoteEvent GiveGold/dll harus hanya ada saat RunService:IsStudio() di server.

## Pindah ke Linux dan perbaikan balance skill (2026-11-24, Claude Code)

- Toolchain di `mise.toml`: rojo 7.7.0, luau, stylua, selene. Uji offline: `python3 tests/offline/run_combat.py`, `run_tower.py`, `run_onboarding.py` (luau Linux).
- Studio lewat Vinegar Flatpak, place id `102115031390106`, sinkron disk ke Studio `tools/serve-sync.sh` (:8765), MCP Studio `tools/studio-mcp.sh`. Studio tidak kuat di RAM 5 GB dan dihapus total 2026-11-26.
- Commit: `21b4512` setup Linux, `b37c946` Judgment A/B dihitung dari pukulan biasa crab (1,34× dan 0,84×, rata 1,3 dan 1,7 pukulan lv5 sampai 150) + Steadfast jadi pengurang damage, `d368dd6` Resilience (Grit_B) potong 40% di atas 2% HP plus +10% HP, Steadfast potong 60% di atas 2%, `6efa4f0` Whirlwind_A burst 8 → 7.
- `run_combat.py` cek 11: ke-50 skill harus berefek dan dalam batas kalibrasi di lv10, lv60, lv150. Terbukti menangkap angka lama Whirlwind.
- Sheet "Skill Database" disamakan dengan GDD. Sumber angka sebenarnya tetap `Config.luau`.
- Belum dikerjakan (butuh Studio): cek place "Modified 9:57" dari sesi crash, hapus `Script.TestHarness`, uji balance di Play, uji armor dengan pemain, save place. Rincian di `HANDOFF_scripting.md` §10.10.

## Terkait

[[Roblox di Laptop Ini]]
