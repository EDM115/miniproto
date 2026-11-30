# 04 — Test Suite Quality, Bloat & Coverage Gaps

Back to [Audit Index](./README.md).

## Suite Snapshot

- **Measured run:** `.venv\Scripts\python.exe -m pytest -q --durations=25` -> **`2,229 passed, 9 skipped in 194.92s (3m 14s)`**.
- **Rust tests:** `cargo test --all-features` -> **`31 passed, 0 failed in 0.59s`**.
- **Structure:** 50 root test files (31,345 lines) + 3 gated live files (`tests/integration/`) + 1 opt-in stress file (`tests/stress/`) + 1 orphaned empty `tests/support/`.
- **Tooling inflation:** **21 of 50 root test files (7,444 lines, 244 test functions)** test internal `tools/` scripts (10 files / 2,279 lines solely for `tools/bench/`, 5 files / 2,417 lines for `tools/docs/`, plus `release_artifacts`, `release_check`, `cli_contracts`, and 3 schema-tooling files) rather than `miniproto` library behavior.

---

## Anti-Patterns, `AGENTS.md` Violations & Bloat

### [TEST-01] Direct `AGENTS.md` violations asserting literal prose, file lists, and stage names

`AGENTS.md` explicitly states: *"Do not add tests that validate something else than intended behavior, ex checking if a file contains exactly these words."* Multiple tests violate this directly:

- **Evidence:**
  - `tests/test_documentation.py:35-53` — asserts exact 7 filenames under `docs/codebase/` and literal frontmatter substrings (`"generated: false"`, `"slug: /project/codebase/..."`).
  - `tests/test_documentation.py:194-239` — asserts 25+ exact Markdown prose strings/table cells/headings (`"## Result type\n\n`Updates`"`, `"TDLib → Telegram Desktop → Core JSON"`).
  - `tests/test_documentation_cli.py:24-37` — hardcodes `len(configuration.python.module_names) == 32`, exact first/last module names, and exact `("pnpm", "install", "--frozen-lockfile")`.
  - `tests/test_release_check.py:132-177` — hardcodes an exact ordered list of 22 stage names and literal string `"Documentation tooling is not present"`.
  - `docs-site/tests/site.spec.ts:32-34, 129-145` — hardcodes exact marketing copy (`"five-minute quickstart"`, `"browse the raw api"`) and 9 exact sidebar group headings.
- **Impact:** Breaks on routine prose/doc/CLI/workflow improvements without catching user-facing bugs.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Delete literal-wording, exact-count, and exact-filename assertions; keep behavioral invariants (valid links, frontmatter schema parseability, manifest integrity).

### [TEST-02] Segregate bloated `tools/` meta-tests and delete redundant/mock-mirroring tests

- **Evidence:**
  - **10 benchmark meta-test files (2,279 lines, 97 tests):** `test_live_media_limit_benchmark.py` (752 L), `test_benchmark_path_semantics.py` (342 L), `test_benchmark_reporting.py` (291 L), `test_benchmark_acceptance.py` (133 L), `test_benchmark_matrix.py` (125 L), `test_media_scheduler_benchmark.py` (74 L), `test_benchmark_session_crypto_backends.py` (68 L), `test_benchmark_session_provisioning.py` (54 L), `test_multi_session_download_benchmark.py` (43 L), `test_benchmark_native_fallback_crypto.py` (26 L).
  - **Release/CLI subprocess scaffolding:** `tests/test_release_artifacts.py` (500 L) slices shell snippets out of `.github/workflows/publish-release.yml` and invokes `bash.exe` 15x with fake `curl`/`gh`/`cargo` shell functions; `tests/test_release_check.py:211` spawns two nested `pytest --collect-only` subprocesses.
  - **Redundant & mock-mirroring tests:** `tests/test_performance_primitives.py:1-22` duplicates `test_crypto_vectors.py` / `test_tl_codec.py` with zero timing assertions; `tests/test_client.py:55-76` monkeypatches `_invoke_via_sender` just to check forwarded kwargs; `tests/test_media_download.py:563-569` checks a trivial dict lookup; `tests/support/__init__.py` is orphaned.
- **Effort:** M | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Move genuinely useful tooling checks into `tests/tools/` (excluded from the fast default library suite or behind a marker), delete `test_performance_primitives.py` and `tests/support/`, and collapse trivial CLI arg-parsing tests for `tools/bench/`.

### [TEST-03] 195-second test runtime driven by repeated full schema generation & unmocked sleeps

- **Evidence (from live `pytest --durations=25`):**
  - **~48+ seconds in `tests/test_schema_generation.py`**: 14 separate test functions each take `1.59 s`–`12.03 s` (`test_generated_committed_raw_modules_match_full_schema_metadata`: `12.03 s`, `test_generation_refreshes_rust_fast_path_schema_pins_...`: `11.54 s`, plus 12 tests at `1.6–3.5 s` each) regenerating the full/sliced schema repeatedly without a shared module-scoped fixture.
  - **`16.51 s` in one test**: `tests/test_media_download.py::test_download_requests_always_satisfy_telegram_alignment_rules`.
  - **`7.14 s` in one test**: `tests/test_updates.py::test_callback_only_delivery_exceeds_queue_capacity[raise-1000]` (re-persisting session 1,000 times).
  - **`~13 s` of unmocked real flood sleeps**: `test_download_file_floods_do_not_consume_the_transient_retry_budget` (`4.47 s`), `test_upload_file_floods_do_not_consume_the_transient_retry_budget` (`4.30 s`), `test_download_file_flood_wait_does_not_reduce_concurrency` (`2.09 s`), `test_download_file_flood_sleeps_hold_their_slot_without_backfill` (`1.93 s`), plus real `asyncio.sleep(1.0)` / `0.2` / `0.05` polling loops in `tests/test_transport_runtime.py:436-508, 1103-1126, 1542-1580` and `tests/test_media_download.py:1165, 2494-2515, 3213`.
  - **Windows timer flakiness:** `tests/test_benchmark_reporting.py:100-118` uses `LoopLagProbe(interval_s=0.001)` with `4 ms` / `12 ms` sleeps against Windows' 15.6 ms clock tick.
- **Effort:** M | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Share generated schema outputs via a module-scoped fixture in `test_schema_generation.py`; inject fake sleep/clock helpers into flood-wait, reconnect-pacing, keepalive, and idle-reaper tests; replace fixed server sleeps with `asyncio.Event` barriers.

---

## Dangerous Coverage Gaps (Discriminating-Testing Audit)

### [TEST-04] Tautological auth/SRP/RSA tests with shared-logic oracles

- **Evidence:**
  - `tests/test_auth.py:440-458` — `test_password_srp_accepts_official_group` and `test_password_srp_accepts_248_byte_b` check only `len(result.A) == 256` and `len(result.M1) == 32` — never verifying exact `A`/`M1` bytes against an independent SRP-6a server verifier.
  - `tests/test_auth.py:496-535` — 2FA login test uses `empty_password_state()`, never exercising real SRP end-to-end.
  - `tests/test_auth.py:213-214, 372-378` and `tools/bench/fake_mtproto.py:16-27, 296, 409-431` — RSA tests use trivial `exponent=1` (identity modexp) and import `encode_server_dh_answer`, `compute_new_nonce_hash`, and `server_salt` from `miniproto.auth.key_exchange` itself; `DhGenFail`, `ServerDHParamsFail`, and nonce-mismatch rejections have 0 tests.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Add an independent server-side SRP-6a oracle asserting exact `A` and `M1` bytes (plus full 2FA sign-in with SRP), test `rsa_pad` against a real `e=65537` RSA keypair with independent decryption, and cover `DhGenFail`/`ServerDHParamsFail`/nonce-mismatch paths without monkeypatching crypto helpers.

### [TEST-05] Tautological CDN tests & untested `verify_cdn_part`

- **Evidence:**
  - `tests/test_media_download.py:2710, 2744, 2771, 2813` and `tests/test_fake_server_acceptance.py:444` — all 5 CDN tests encrypt fixtures using `decrypt_cdn_chunk` (the function under test!).
  - `tests/test_media_download.py:2849-2856` — uses symmetric `b"\x00" * 32` at block-aligned `offset=32`.
  - Unaligned `offset % 16 != 0`, 32-bit counter overflow, invalid key/IV lengths, non-positive `FileHash.limit`, 1 MiB boundary crossing, and `verify_cdn_part` (`src/miniproto/media/cdn.py:150-208`) have 0 coverage.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Encrypt CDN test fixtures with an independent `cryptography` AES-256-CTR oracle at non-zero block-aligned and unaligned offsets (e.g., `offset=19`, `offset=131072+5`), and cover every error branch (or remove dead `verify_cdn_part`).

### [TEST-06] Missing multi-threaded / free-threaded concurrency, SOCKS5 auth, `bad_msg_notification`, `file_id`, and message-helper tests

- **Evidence:**
  - **Free-threaded & SQLite concurrency (`tests/test_free_threaded_runtime.py:1-33`, `tests/test_session_storage.py:500-560`):** `test_free_threaded_runtime.py` runs a single-threaded subprocess (which is why the live `TransportCodec` `RuntimeError: Already borrowed` crash on `3.15.2t` went undetected!); `test_session_storage.py` never tests concurrent OS threads or competing `EncryptedSQLiteSessionStorage` instances.
  - **SOCKS5 proxy (`src/miniproto/connection/transport.py:224-341` vs `tests/test_transport_runtime.py:2728-2841`):** Only 1 no-auth IPv4 happy path is tested; RFC 1929 username/password auth, IPv6 (`ATYP=4`), IDNA domain (`ATYP=3`), error replies, invalid URLs, and socket cleanup on error have 0 tests.
  - **`bad_msg_notification` (`tests/test_transport_runtime.py:1400-1446`):** Only codes `16` and `48` appear in the entire suite; code `17` (clock ahead), terminal codes `18–35`/`64`, and retry exhaustion have 0 tests.
  - **Rust unit tests (`rust/miniproto/src/crypto.rs:1229-1255`, `transport.rs:703`):** Framing uses symmetric `[7; 40]` (cannot detect byte reordering); `crypto.rs` lacks known-answer ciphertext vectors for IGE/CTR/CBC/MTProto KDF and `pq_factorize` edge cases.
  - **`file_id.py` (431 L -> only 4 tests in `tests/test_file_id.py`)** and **`edit_message`/`delete_messages`/`get_history` (`tests/test_messages.py:191-319`):** Missing coverage for `PhotoSizeProgressive`, boolean JSON injection (`True`/`False` for int fields), empty `delete_messages` rejection, optional edit flags, and `MessagesChannelMessages`/`MessagesMessagesSlice`.
- **Effort:** M | **Risk:** LOW | **Confidence:** HIGH
