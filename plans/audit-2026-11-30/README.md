# `miniproto` Full Codebase Audit (`0.1.1`, Layer 234)

- **Audited commit:** `c25206e440dac62cccb28ab4a5288bde46a2e9b0`
- **Date:** 2026-11-30
- **Scope:** Full repository (`src/miniproto/`, `rust/miniproto/`, `tools/`, `tests/`, `.github/workflows/`, `docs/`, `docs-site/`, `pyproject.toml`, `Cargo.toml`, `plans/`)
- **Method:** 7 parallel deep-dive passes (`gemini-4-neon`), direct source vetting against official Telegram MTProto documentation, full local test/lint/typecheck/Rust/Astro checks, benchmark runs, `-X importtime` profiling, and 15+ live reproductions on CPython `3.14.7`, `3.15.2`, and free-threaded `3.15.2t`.

## Audit Reports by Axis

1. [Security, Protocol & Correctness Findings](./01-security-and-correctness.md)
2. [Performance Bottlenecks & Benchmark Audit](./02-performance.md)
3. [Packaging, Dead Code & CI Hygiene](./03-packaging-dead-code-and-ci.md)
4. [Test Suite Quality, Bloat & Coverage Gaps](./04-tests-quality-and-gaps.md)
5. [Documentation, `docs-site` Bugs & AI-Slop Prose](./05-docs-site-and-ai-slop.md)
6. [Second-pass findings (Claude Opus 5.5): vetted, measured, plus prior-audit corrections](./06-second-pass-findings.md). Raw, unvetted subagent findings are in [`second-pass-raw/`](./second-pass-raw/)

## Verification Baseline

| Check | Command | Result | Notes |
| --- | --- | --- | --- |
| Python format | `.venv\Scripts\ruff.exe format --check .` | **FAIL (exit 1)** | 2 unformatted files on `master`: `tools/ci_summary.py`, `tools/release_artifacts.py` |
| Python lint | `.venv\Scripts\ruff.exe check .` | PASS | 0 issues |
| Python types | `.venv\Scripts\ty.exe check` | PASS | 0 issues |
| Python tests | `.venv\Scripts\python.exe -m pytest -q --durations=25` | PASS | `2,229 passed, 9 skipped in 194.92s` (live & stress gates off; `uv run` alone fails on hosts whose default `rustc` is `1.99.1 < 1.100`) |
| Rust format | `cargo fmt --check` | PASS | 0 diffs |
| Rust lint | `cargo clippy --all-targets --all-features -- -D warnings` (Rust `1.100.1`) | PASS | 0 warnings |
| Rust tests | `cargo test --all-features` (Rust `1.100.1`) | PASS | `31 passed, 0 failed` |
| Docs site lint & check | `pnpm --dir docs-site run lint && pnpm --dir docs-site run check` | PASS | `oxlint` + `astro check`: 0 errors, 0 warnings (content sync alone took `1m 10s`) |
| Benchmarks | `benchmark_runtime_paths`, `benchmark_native_fallback_crypto`, `benchmark_transport_framing`, `benchmark_tl_fast_paths`, `-P -X importtime` | RUN | Key bottlenecks empirically reproduced (see [02-performance.md](./02-performance.md)) |

**Not run:** Live credentialed Telegram integration tests (`tests/integration/`), opt-in stress tests (`tests/stress/`), and Playwright browser E2E (`docs-site/tests/site.spec.ts`).

## Master Priority Table (Ordered by Leverage)

| # | Finding | Axis | Impact | Effort | Risk | Confidence | Verified |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | PowerShell command injection in `.github/workflows/live-media-bench.yml` with 13 Telegram secrets in `env:` | [Security](./01-security-and-correctness.md#sec-01-powershell-command-injection-in-live-media-benchyml-with-13-secrets-in-env) | **Critical** | S | LOW | HIGH | Code |
| 2 | `quick_ack_token_raw` hashes ciphertext instead of MTProto 2.0 padded plaintext (never matches Telegram) | [Bug](./01-security-and-correctness.md#bug-01-quick_ack_token-hashes-ciphertext-instead-of-mtproto-20-padded-plaintext) | **High** | M | MED | HIGH | **Live** |
| 3 | `_PlainFileHashVerifier.verify` re-downloads 100% of verified files (5 `UploadGetFile` RPCs for 512 KiB) | [Perf](./02-performance.md#perf-01-_plainfilehashverifierverify-re-downloads-100-of-the-file) | **High** | S | LOW | HIGH | **Live** |
| 4 | `iter_download` HOL window stall + permanent 3 ms stagger floor (`media_download_8m` = 326 ms vs upload 11.7 ms — **28x slower in-memory**) + broken `_AdaptivePartSizer` | [Perf](./02-performance.md#perf-02-iter_download-stagger-floor-hol-window-stall-and-broken-_adaptivepartsizer) | **High** | M | MED | HIGH | **Live** |
| 5 | Wheel installs top-level `site-packages/tools/` (4.63 MiB raw / 34% of zip + global namespace collision + 19 internal scripts) | [Packaging](./03-packaging-dead-code-and-ci.md#pkg-01-wheel-bundles-tools-into-top-level-site-packagestools-and-installs-19-internal-scripts) | **High** | M | MED | HIGH | **Live** |
| 6 | `UpdateManager` `pts=0` gap logic silently drops unseen channel messages forever and issues invalid `pts=0` RPCs; `NewMessage.message.media` leaks raw TL `MessageMediaEmpty` | [Bug](./01-security-and-correctness.md#bug-02-updatemanager-drops-unseen-channel-messages-forever-and-has-fatal-drainerstate-bugs) | **High** | M | MED | HIGH | **Live** |
| 7 | `TransportCodec` crashes with `RuntimeError: Already borrowed` under free-threaded Python `3.14t`/`3.15t` (`gil_used = false`) | [Bug](./01-security-and-correctness.md#bug-03-transportcodec-crashes-with-runtimeerror-already-borrowed-on-free-threaded-python) | **High** | S | LOW | HIGH | **Live** |
| 8 | `_SAFE_RETRY_PREFIXES` (`"payments.can"`) auto-retries destructive `payments.cancelStarGiftOnchain*` financial RPCs | [Bug](./01-security-and-correctness.md#bug-04-destructive-financial-and-side-effecting-rpcs-classified-as-retry_safetrue) | **High** | S | LOW | HIGH | **Live** |
| 9 | SQLite v1 envelope domain-binding bypass, unauthenticated headers, fixed KDF salt, and cross-DB key reuse | [Security](./01-security-and-correctness.md#sec-02-sqlite-v1-envelope-domain-binding-bypass-unauthenticated-headers-and-cross-db-key-reuse) | **High** | M | MED | HIGH | **Live** |
| 10 | SQLite `_load_sync()` leaks file handles on Windows, legacy `mutate(lambda _: None)` leaves rows behind, and `clear()` fails on corrupted DBs | [Bug](./01-security-and-correctness.md#bug-05-sqlite-handle-leak-broken-legacy-delete-un-clearable-corrupt-db-and-post-commit-keyerror) | **High** | S | LOW | HIGH | **Live** |
| 11 | `download_file(resume=True)` with non-1 KiB `limit < existing` crashes and truncates caller's pre-existing file | [Bug](./01-security-and-correctness.md#bug-06-download_fileresumetrue-crashes-and-truncates-callers-pre-existing-file) | **High** | S | LOW | HIGH | **Live** |
| 12 | `MTProtoSender._validate_bad_message_correlation` fatally kills the connection on `BadServerSalt`/`BadMsgNotification` for non-pending messages (`MsgsAck`, timed-out RPCs) | [Bug](./01-security-and-correctness.md#bug-07-mtprotosender-and-transport-protocol--lifecycle-bugs) | **High** | S | LOW | HIGH | Code |
| 13 | `_write_raw` resets `_last_activity`, defeating read watchdog while keepalive pings run; watchdog calls `writer.close()` instead of `abort()` | [Bug](./01-security-and-correctness.md#bug-07-mtprotosender-and-transport-protocol--lifecycle-bugs) | **High** | S | LOW | HIGH | Code |
| 14 | Main-session DC corruption on `FILE_MIGRATE`/`STATS_MIGRATE` + unlocked migration races + unbounded `_MediaInvokeContext` `FILE_MIGRATE` loop | [Bug](./01-security-and-correctness.md#bug-07-mtprotosender-and-transport-protocol--lifecycle-bugs) | **High** | M | MED | HIGH | Code |
| 15 | `classify_rpc_error` misses all 5 non-trailing `%d` RPC errors (`FILE_REFERENCE_0_EXPIRED`, `FILE_PART_3_MISSING`, etc.), `2FA_CONFIRM_WAIT_%d`, and mis-subclasses `500 MSG_WAIT_FAILED` | [Bug](./01-security-and-correctness.md#bug-08-rpc-error-classification-bare-vectort-tl-16-mib-truncation-and-parity-bugs) | **High** | S | LOW | HIGH | **Live** |
| 16 | Bare `vector<T>` collapsed into boxed `Vector<T>` (`AccessPointRule`, `HelpConfigSimple` wire break) | [Bug](./01-security-and-correctness.md#bug-08-rpc-error-classification-bare-vectort-tl-16-mib-truncation-and-parity-bugs) | **Med-High** | S | LOW | HIGH | **Live** |
| 17 | `tl_encode_bytes`/`tl_encode_string` silently corrupt >= 16 MiB payloads (`len mod 2^24`); decoders accept invalid `0xFF` prefix | [Bug](./01-security-and-correctness.md#bug-08-rpc-error-classification-bare-vectort-tl-16-mib-truncation-and-parity-bugs) | **Med-High** | S | LOW | HIGH | **Live** |
| 18 | Python fallback `aes_256_gcm_*` silently accepts AES-128/192 keys and non-12-byte nonces | [Security](./01-security-and-correctness.md#sec-03-secret-redaction-bypasses-aes-256-gcm-fallback-downgrade-and-proxy-header-injection) | **Med-High** | S | LOW | HIGH | **Live** |
| 19 | `redact_text`, `redact_mapping`, and `ProtocolValidationError.__str__` leak JSON-quoted secrets, proxy URL credentials, `passphrase`, `session_string`, `new_nonce`, and sets | [Security](./01-security-and-correctness.md#sec-03-secret-redaction-bypasses-aes-256-gcm-fallback-downgrade-and-proxy-header-injection) | **Med-High** | S | LOW | HIGH | **Live** |
| 20 | `select_dc_option` (and Telethon export) never exclude `tcpo_only`/`cdn`, fall back to `media_only`, and break IPv6 env parsing | [Bug](./01-security-and-correctness.md#bug-09-media-auth-peers-messages-file-id-and-config-bugs) | **Med-High** | S | LOW | HIGH | Code |
| 21 | `_largest_photo_size` and `file_id.py` skip `PhotoSizeProgressive` | [Bug](./01-security-and-correctness.md#bug-09-media-auth-peers-messages-file-id-and-config-bugs) | **Med-High** | S | LOW | HIGH | **Live** |
| 22 | `_MediaScheduler._grant_one` explodes `deficit_bytes` while blocked and leaks `_grants_by_transfer` | [Bug / Perf](./02-performance.md#perf-03-media-scheduler-cdn-caching-multi-session-copy-and-blocking-event-loop-io) | **Med-High** | S | LOW | HIGH | **Live** |
| 23 | `upload_file` closes file handle before cancelling/joining `produce_parts` worker thread | [Bug](./01-security-and-correctness.md#bug-09-media-auth-peers-messages-file-id-and-config-bugs) | **Med-High** | S | LOW | HIGH | Code |
| 24 | Cold `import miniproto` takes 516–758 ms (eagerly loads 522 KB `raw/errors.py`, builds ~800 exception classes, imports `importlib.metadata`, `_sqlite3`, media/auth) | [Perf](./02-performance.md#perf-04-cold-import-cost-516758-ms-and-133-mb-eager-raw-module-load) | **High** | M | LOW | HIGH | **Live** |
| 25 | 4–5 full-buffer Rust FFI copies + Python->Rust->Python scalar TL decode roundtrips + single-block Rust AES-CTR (4x slower than `cryptography`) | [Perf](./02-performance.md#perf-05-rust-ffi-buffer-copies-scalar-tl-roundtrips-and-unpipelined-aes-ctr) | **High** | M | LOW | HIGH | **Live** |
| 26 | 2x `O(N)` scans over 8,192 `_seen_msg_ids` on every incoming MTProto packet | [Perf](./02-performance.md#perf-06-receive-replay-window-on-scans-sqlite-244s-peer-update-and-observability-allocations) | **Med-High** | S | LOW | HIGH | Code |
| 27 | `peer_cache_10k_update` takes **2.44 seconds** (`index_reconciliation = 96.5 µs`) due to pure-Python byte-by-byte XOR, per-block Python HMAC, dead `_copy_session_data`, and 5+ JSON roundtrips per `mutate()` | [Perf](./02-performance.md#perf-06-receive-replay-window-on-scans-sqlite-244s-peer-update-and-observability-allocations) | **High** | M | MED | HIGH | **Live** |
| 28 | `ci.yml` skips `ruff format --check .` and `cargo fmt --check`, omits PR `opened`/`reopened`, and spawns 24 benchmark runners per PR | [CI / DX](./03-packaging-dead-code-and-ci.md#ci-01-ci-workflow-gaps-redundant-jobs-and-24-runner-pr-overhead) | **Med-High** | S | LOW | HIGH | **Live** |
| 29 | Benchmark flaws: `mtproto_derive_aes_key_iv` reports bogus `17.62x` speedup by hashing 16 KiB inside Python lambda only; no-op semaphore reports GiB/s; 0-field TL roundtrip | [Bench](./02-performance.md#bench-01-benchmark-methodology-bugs-producing-misleading-numbers) | **Med** | S | LOW | HIGH | **Live** |
| 30 | Test suite: 21/50 root files (7,444 lines) test `tools/`, literal-prose assertions violate `AGENTS.md`, `pytest` takes `195 s`, while SRP-6a bytes, CDN decryption, SOCKS5 auth, `bad_msg_notification` 17/32/33, and free-threaded concurrency lack discriminating coverage | [Tests](./04-tests-quality-and-gaps.md) | **High** | M | LOW | HIGH | **Live** |
| 31 | Docs & site: published `0.1.0` PR #4 LLM scratchpad (`pre-merge.md`), broken 404 link & `pagefind: false` bypass, 15 dead `#...` links & `**<strong>kwargs</strong>` in rendered HTML, 44.8 MiB committed bloat (`docs/reference/` + dead brand PNGs), 61 overlapping pages, pervasive AI-slop prose | [Docs](./05-docs-site-and-ai-slop.md) | **Med-High** | M | LOW | HIGH | **Live** |

## Considered & Rejected (Vetted Against Official Specs & Live Code)

- **Padded-intermediate quick-ACK `8..=16` length bound** (`rust/miniproto/src/transport.rs:514`, `src/miniproto/connection/framing.py:303`): Rejected after checking `https://core.telegram.org/mtproto/mtproto-transports#padded-intermediate`. Telegram explicitly specifies **0 to 8** random padding bytes (total **8 to 16** bytes) for padded-intermediate quick ACKs, unlike ordinary padded frames (0–15 bytes). The existing check matches the spec.
- **`TAKEOUT_INIT_DELAY_%d` flood classification** (`src/miniproto/errors.py:482`): Verified live that `classify_rpc_error(RpcError("TAKEOUT_INIT_DELAY_3600", code=420))` returns `TakeoutInitDelay(FloodWait)` with `seconds=3600`.
- **SRP-6a math in `src/miniproto/auth/password.py`**: Verified against an independent server-side SRP-6a oracle (`A` and `M1` match 100%). The defects are missing test oracle assertions, synchronous event-loop blocking, and edge-case validation (`has_password=True, current_algo=None` and `< 248`-byte `srp_B`).
- **`aes_256_ctr_crypt` default backend routing** (`src/miniproto/crypto/native.py:809`): Already routes to `cryptography` when installed; Rust's 4x slower single-block AES-CTR therefore impacts Windows ARM64, Intel macOS, and minimal installs without `cryptography`.
- **`AGENTS.md` GitHub Actions / Docker / Node major-tag rule**: Verified compliant across all 7 workflows, `docs-site/Dockerfile`, and `.node-version` (`astral-sh/setup-uv@v10.4.0` is explicitly exempted; PyPA manylinux/musllinux images use date tags).
- **Settled `docs/THOUGHTS.md` decisions**: Deferred incoming salt strict equality, `Username.active` peer selection, and On-Hold Rust library consumption (`plans/2026-08-19-rust-library-consumption-plan.md`) were respected and not re-filed as bugs.

## Recommended Execution Order

1. **Wave A — Security & CI Hygiene (S):** Fix `live-media-bench.yml` injection, add `ruff format --check .` + `cargo fmt --check` + `opened`/`reopened` triggers to `ci.yml`, format the 2 drifting files, fix `redaction.py`, `ProtocolValidationError.__str__`, `aes_256_gcm_*` fallback validation, and `ConnectionEndpoint.host`.
2. **Wave B — Protocol & Data-Safety Bugs (M):** Fix `quick_ack_token`, `TransportCodec` `3.14t`/`3.15t` thread safety, `_SAFE_RETRY_PREFIXES`, `download_file(resume=True)` truncation, SQLite handle leak / v1 bypass / legacy delete / corrupt `clear()`, `UpdateManager` `pts=0` + `NewMessage.message.media`, `MTProtoSender` bad-message/watchdog/migration/reconnect bugs, bare `vector<T>`, TL 16 MiB/`0xFF`, and non-trailing `%d` RPC errors.
3. **Wave C — Performance (M):** Fix `_PlainFileHashVerifier` double-download, `iter_download` stagger floor + HOL stall + `_AdaptivePartSizer`, CDN redirect/hash caching, `_MediaScheduler` deficit explosion, `storage.py` XOR/JSON churn (2.44 s -> ms), lazy `errors`/`raw` imports, Rust `Cow<'_, [u8]>` zero-copy + `encrypt_blocks`, and `MTProtoState` min-heap.
4. **Wave D — Packaging, Tests & Docs Cleanup (M–L):** Remove `tools/` and 19 internal scripts from wheels, relax `~=X.Y.Z` runtime pins, fix benchmark bugs, prune `AGENTS.md`-violating doc tests + speed up `pytest` + add discriminating SRP/CDN/SOCKS5/`3.15t` tests, delete `pre-merge.md` & 7.3 MiB dead brand assets, consolidate the 61 authored docs with a `stop-slop` rewrite, and move `docs/reference/` generation to CI / Astro dynamic routes.
