---
tipe: proyek
proyek: Bot Trading
tanggal: 2026-12-14
---

# Perluasan Pair dan Hambatan Entry

Salinan dokumentasi teknis dari `doc/lead-entry-expansion.md` pada 2026-12-14. Waktu observasi dalam teks tetap historis. Status terkini: [[Status Bot Trading 2026-12-14]].

# Lead entry expansion — 2026-12-14 12:08 WIB

Applied to the running native engine: all 13 Uji BTC test teams now have the same 32-pair USDT allowlist and leadPairRotation=true. All 241 executor bots remain running on Binance Spot Testnet. No engine restart, pause, forced position closure, budget edit, strategy/timeframe edit, or risk-limit relaxation was performed.

Validated against the public Testnet exchangeInfo endpoint: 535 USDT symbols reported TRADING with isSpotTradingAllowed. Each selected pair additionally returned 20 valid positive 15-minute closes. Selected minNotional values are 1 or 5 USDT.

Pairs: AAVEUSDT, ADAUSDT, ALGOUSDT, APTUSDT, ARUSDT, ATOMUSDT, AVAXUSDT, BNBUSDT, BTCUSDT, DOGEUSDT, DOTUSDT, ETCUSDT, ETHUSDT, FETUSDT, FILUSDT, HBARUSDT, ICPUSDT, INJUSDT, LINKUSDT, LTCUSDT, NEARUSDT, PEPEUSDT, RENDERUSDT, SEIUSDT, SOLUSDT, SUIUSDT, TIAUSDT, TRXUSDT, UNIUSDT, WIFUSDT, XLMUSDT, XRPUSDT.

Prepared in this worktree: count actual open positions (including paused holdings) in AI team context, filter entry candidates using the native engine's cluster/allowlist/daily-loss rules, schedule flat rotating Testnet traders independently of their strategy timeframes, bounded/fair AI concurrency, network timeouts, and compact single-flight MCP synchronization.

A separately exported temporary recovery installer is implemented and tested. It coordinates legacy AI results to prevent duplicate writers, scopes itself to the 13 named Binance Testnet teams, uses native command guards for every pair/AI application, and has a stop() method restoring original handlers. It preserves native market ticks, TP/SL, controls and non-target bots. If installed, it lasts only until page reload; the source patch still requires normal frontend deployment for persistence.

Runtime installation of that temporary recovery is NOT verified. Safari Web Inspector lost its active target/window; CUA now reports cgWindowNotFound for both Safari and CariCuan. The native state file continues to update. Do not claim entry-block recovery or installation success without checking window.ccTeamEntryRecovery and observing new evaluations/PAIR_KEEP/native entry logs. User has been asked to ensure the Mac is unlocked and CariCuan visible. No deployment access has been established, and no code was pushed.

Validation: frontend TypeScript check passed; frontend production build passed; 30 targeted tests passed across five suites. Root main checkout remains clean.

UI cleanup on reconnect: an empty/test-only Web Inspector console snippet named Lead AI Testnet Entry Recovery may exist. Safari Show features for web developers was enabled for inspection (original value off). Restore that preference when diagnostic work is finished, after confirming it does not remove a required running inspector session.
