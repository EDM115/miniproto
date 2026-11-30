# 02 — Performance Bottlenecks & Benchmark Audit

Back to [Audit Index](./README.md).

## Live Measurements Collected on This Machine

- **Host:** Windows 11 x64 (`AMD64`, Intel Family 6 Model 181), CPython `3.14.7` (`.venv`) and `3.15.2`, compiled `miniproto._native` (`0.1.1`).

### `benchmark_runtime_paths` (`winloop 0.8.4`)

| Metric | Measured Value | Significance |
| --- | --- | --- |
| `media_upload_8m_concurrency_8` | **11.708 ms** median (`683 MiB/s` in-memory) | Fast baseline |
| `media_download_8m` | **326.231 ms** median (`24.5 MiB/s` in-memory) | **27.9x slower than upload** with zero network latency (caused by `_DownloadDelayGate` stagger!) |
| `peer_cache_10k` cold build | **1,128.029 ms** | 1.13 s cold load for 10k peers |
| `peer_cache_10k_update` end-to-end | **2,442.218 ms** (`index_reconciliation = 96.5 µs`) | **25,300x** overhead in `EncryptedSQLiteSessionStorage` serialization/HMAC/XOR |
| `update_dispatch_10k` | 18.982 ms median | Good |
| `pending_slot_reserve_release_100k` | 20.289 ms (`186.8 ns/pair`) | Acceptable |

### `benchmark_native_fallback_crypto --mode smoke`

| Case | Rust Native Median | Fallback (`cryptography`/stdlib) Median | Reported Speedup | Notes |
| --- | ---: | ---: | ---: | --- |
| `aes_ige_roundtrip_16k` | 0.045 ms | 3.657 ms | **81.26x** | Genuine major Rust win |
| `mtproto_decode_message_16k` | 0.032 ms | 2.466 ms | **76.33x** | Genuine major Rust win |
| `mtproto_encode_message_16k` | 0.031 ms | 2.228 ms | **72.10x** | Genuine major Rust win |
| `mtproto_encrypt_payload_1m` | 2.704 ms | 113.633 ms | **42.03x** | Genuine major Rust win |
| `tl_encode_decode_int_vector_10k` | 0.281 ms | 5.900 ms | **20.99x** | Genuine Rust win (still pays Python `list -> tuple` wrap) |
| `mtproto_derive_aes_key_iv` | 0.001 ms | 0.014 ms | *17.62x (BOGUS)* | Python lambda re-hashes 16 KiB `mtproto_message_key` (`0.014 ms`!) inside loop |
| `sha256_1m` | 1.000 ms | 0.498 ms | **0.50x** | OpenSSL `hashlib` is 2x faster (Rust export is dead in `native.py`) |
| `aes_ctr_1m` | 3.197 ms | 0.789 ms | **0.25x** | Rust is **4x slower** due to single-block serial `encrypt_block` (hits Win ARM64 / Intel macOS) |

### `benchmark_transport_framing --mode smoke` & `benchmark_tl_fast_paths`
- Framing speedups: `tcp_abridged` **6.36x**, `tcp_intermediate` **3.99x**, `tcp_padded_intermediate` **4.22x** (note: padded benchmark never adds padding bytes).
- Generated TL hot mix (`benchmark_tl_fast_paths`): **1.67x** median speedup (`1.554 ms` native vs `2.595 ms` fallback).

---

## Performance Findings

### [PERF-01] `_PlainFileHashVerifier.verify` re-downloads 100% of the file

- **Evidence:** `src/miniproto/media/download.py:466-475, 648-680` — checks `if hash_offset == offset and hash_limit == len(payload):` before falling into `_validated_interval()` -> `_fetch_and_verify_interval()`, which issues fresh `upload.getFile` RPCs for every 128 KiB hash block.
- **Live reproduction:** Downloading a single `512 KiB` part with `verify_plain_hashes=True` executed **5 `UploadGetFile` RPCs**: `[(0, 524288), (0, 131072), (131072, 131072), (262144, 131072), (393216, 131072)]`.
- **Impact:** Doubles total downloaded bytes and issues 4x–8x extra sequential `upload.getFile` RPCs whenever `verify_plain_hashes=True` (default part sizes 512 KiB–1 MiB never equal Telegram's 128 KiB `FileHash` blocks).
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Replace exact equality with containment (`if offset <= hash_offset and hash_end <= end:`) and hash `payload[hash_offset - offset : hash_end - offset]` in memory, reserving `_validated_interval()` strictly for hash blocks extending beyond `[offset, end)`.

### [PERF-02] `iter_download` stagger floor, HOL window stall, and broken `_AdaptivePartSizer`

- **Evidence:**
  - `src/miniproto/media/download.py:75-78, 725-752, 1378-1379` — `_DownloadDelayGate` sleeps `50ms + 40ms + 32ms + 25.6ms + 20.5ms + 16.4ms ≈ 185 ms` sequentially during initial fill and retains `_STAGGER_FLOOR = 0.003` (3 ms) forever on *every* part (on Windows' default 15.6 ms timer tick, every 3 ms sleep stalls ~15.6 ms — directly explaining why `media_download_8m` takes **326 ms** in-memory vs **11.7 ms** for upload!).
  - `src/miniproto/media/download.py:1388-1445` — completed out-of-order parts sit in `ready[request_offset]` without calling `window.release(charge)` or `fill_window()` until `next_yield_offset` completes and yields. Any single slow or retried earlier part stalls every other concurrency slot idle.
  - `src/miniproto/media/download.py:62, 66, 1347-1349, 2845-2878` — `_AdaptivePartSizer` compares `sum(received_size) / sum(per_part_duration)` across overlapping concurrent requests. Early staggered 512 KiB parts have little queuing contention; later 1 MiB probes run under full concurrency with higher per-part latency, causing `throughput_regressed` to lock downloads permanently at 512 KiB (2x RPCs).
- **Impact:** Primary root cause of the ~3x real-world download speed deficit noted in `docs/THOUGHTS.md:14` and the 28x in-memory download/upload gap in `benchmark_runtime_paths`.
- **Effort:** M | **Risk:** MED | **Confidence:** HIGH
- **Fix sketch:** Separate active network slots (`len(pending)`) from total buffered bytes (`in_flight_bytes + ready_bytes`) so `fill_window()` launches new parts immediately as tasks finish while total buffered bytes remain under `max_in_flight_bytes`; decay `_DownloadDelayGate` to `0.0` (or activate stagger only after flood/jitter signals); measure `_AdaptivePartSizer` using aggregate wall-clock window throughput (`bytes / (window_end - window_start)`) or default full downloads directly to 1 MiB.

### [PERF-03] Media scheduler, CDN caching, multi-session copy, and blocking event-loop I/O

- **Evidence:**
  1. **Scheduler deficit explosion & CPU waste** (`src/miniproto/media/scheduler.py:194-198, 410-443, 504-520`): when capacity is saturated, `_grant_one` loops `max_passes = max_bytes // 64 KiB` (128 iterations at default 8 MiB) and unconditionally adds `64 KiB` to `deficit_bytes` on every pass. **Live repro:** 1 blocked 512 KiB acquire inflated `deficit_bytes` to `1,048,576` bytes (leaving `589,824` surplus *after* granting), breaking DRR fairness; `_grants_by_transfer` and `_last_granted_state` leak closed transfers.
  2. **Uncached CDN redirects & sequential 128 KiB CDN RPCs** (`src/miniproto/media/download.py:2166-2191, 2295-2320`, `src/miniproto/media/cdn.py:100-146, 289-302`): every part hits the origin DC, discards `CdnRedirect` and `FileHash`es, and makes 4–8 sequential 128 KiB `upload.getCdnFile` calls instead of caching the redirect/hashes and fetching aligned 512 KiB–1 MiB CDN ranges in one RPC.
  3. **Multi-session 2x disk usage & `os.fsync` copy stall** (`src/miniproto/media/multi_session.py:93-163`): copies 100% of completed part files into a second temp file at 100% network completion and calls `os.fsync()` (also omits `output.flush()` for caller `BinaryIO` streams). Write each worker's range directly to its planned offset in one shared temporary file.
  4. **Synchronous filesystem I/O on the asyncio event loop** (`src/miniproto/media/upload.py:428-433, 446-495`, `src/miniproto/media/download.py:1625-1626, 2916-2945, 2996-3004`): `TemporaryFile` writes (up to 2 GiB), `open`, `mkdir`, `stat`, `truncate`, `seek`, `close`, and `unlink` execute synchronously on the event loop thread. Wrap in `asyncio.to_thread()`.
- **Effort:** M | **Risk:** MED | **Confidence:** HIGH

### [PERF-04] Cold import cost (516–758 ms) and 1.33 MB eager raw module load

- **Evidence:**
  - Live `python -P -X importtime -c "import miniproto"` measured **516 ms** (CPython `3.15.2`, up to `758 ms` first run):
    - `miniproto.event_loop` (`268 ms` cum, pulls `asyncio`)
    - `miniproto.client` (`130 ms` cum) -> `miniproto.auth` (`114 ms`) -> `miniproto.session.storage` (`79.6 ms`, pulls `concurrent.futures`, `logging`, `_sqlite3`) + `miniproto.media` (`43.4 ms`) + `miniproto.errors` (`30.0 ms`, pulls `importlib.metadata` at `29.5 ms`).
  - `src/miniproto/errors.py:665-677, 745` — calls `_register_generated_rpc_error_classes()` at import time, parsing `src/miniproto/raw/errors.py` (522 KB, 13,410 lines, 818 `RawRPCErrorSpec` dataclasses + unused `METHOD_TO_ERROR_NAMES`) and dynamically calling `type(...)` ~800 times on every `import miniproto`.
  - `src/miniproto/raw/__init__.py:3` — `from miniproto.raw import errors, functions, types` forces loading **1.33 MB** of generated Python (`_registry.py` 612 KB + `errors.py` 522 KB + `types.py` 128 KB + `functions.py` 70 KB) whenever *any* `miniproto.raw.*` submodule is touched.
  - `src/miniproto/raw/errors.py:13384-13399` — `rpc_error_for_name` / `rpc_errors_for_name` do an `O(N)` linear scan over all 818 items on every call.
- **Effort:** M | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Use PEP 562 module `__getattr__` in `miniproto.errors` (lazily synthesizing generated RPC error subclasses on access or in `classify_rpc_error` from a compact `(template, code)` table, omitting doc descriptions and `METHOD_TO_ERROR_NAMES` from runtime import) and in `miniproto.raw/__init__.py`; compact `_registry.py` by mapping constructor IDs to integer bucket indices instead of repeating `"miniproto.raw._types_shards.bucket_NN"` 2,645 times.

### [PERF-05] Rust FFI buffer copies, scalar TL roundtrips, and unpipelined AES-CTR

- **Evidence:**
  1. **4–5 full-buffer copies per media packet** (`rust/miniproto/src/crypto.rs:115-445`, `mtproto.rs:93-102, 134-137, 178-191, 237-238`, `transport.rs:50`, `tl.rs:193, 465-469`, `src/miniproto/crypto/native.py:662, 725`): 17 `#[pyfunction]`s take owned `Vec<u8>` instead of zero-copy `Cow<'_, [u8]>`; `mtproto_encode_message_raw` allocates 3 full buffers (`plaintext`, `ciphertext`, `packet`); `append_tl_bytes` allocates a separate full-size `Vec` per chunk; `native.py` copies with `bytes(...)` before FFI.
  2. **Scalar TL FFI roundtrips & O(N) vector re-wrapping** (`src/miniproto/crypto/native.py:1148-1305, 1396-1443`, `rust/miniproto/src/tl.rs:577, 599, 687-695`, `tools/schema/generate.py:1165-1208`): `tl_decode_int128`/`int256` cross FFI into Rust only to `PyModule::import(py, "builtins")` and call Python `int.from_bytes`; Rust `tl_decode_int_vector`/`long_vector` return Python `list` (confirmed live in `.venv`), forcing `native.py` to run `tuple(int(v) for v in values)` in Python; generated non-fast-path `_serialize` crosses FFI and allocates tiny `bytes` per scalar field instead of `struct.Struct` packing into a shared `bytearray`.
  3. **Unpipelined single-block Rust AES-CTR/CBC** (`rust/miniproto/src/crypto.rs:711-747`): processes 16 bytes per `encrypt_block`/`decrypt_block` with byte-by-byte XOR, measured live at **3.197 ms/MiB (`0.25x` vs `cryptography` 0.789 ms/MiB)**; batching 8–16 blocks with `encrypt_blocks`/`decrypt_blocks` exploits AES-NI/VAES/NEON on Windows ARM64 and Intel macOS where `cryptography` is absent.
  4. **Per-call import/FFI probes** (`src/miniproto/mtproto/quick_ack.py:29-37`, `src/miniproto/crypto/native.py:994-1002`): `quick_ack_token` calls `import_module("miniproto._native")` on every call; `_native_session_crypto_function` calls `_native_impl.native_available()` + `getattr` on every `aes_256_gcm_*` / `scrypt_derive`.
- **Effort:** M | **Risk:** LOW | **Confidence:** HIGH

### [PERF-06] Receive replay-window `O(N)` scans, SQLite 2.44 s peer update, and observability allocations

- **Evidence:**
  1. **2x `O(N)` replay-window scans per packet** (`src/miniproto/mtproto/state.py:33, 239, 279-280`): `_IncomingReplayWindow.__init__` runs `min(retained)` and `_commit_incoming_batch` runs `heapq.nsmallest(excess, self._seen_msg_ids)` across all 8,192 entries on every single received packet. Maintain a companion min-heap (`O(1)` floor, `O(log N)` eviction).
  2. **Session storage 2.44 s peer update & per-update full rewrite** (`src/miniproto/session/storage.py:397, 413-431, 445, 482-494, 665-675, 925-948`; `src/miniproto/client.py:173-177, 264-272`; `src/miniproto/updates/manager.py:258, 341-361, 701-714`):
     - `_xor_bytes` runs a pure-Python byte-by-byte generator loop instead of `crypto.native.xor_bytes`; `_keystream` calls Python `hmac.new` per 32-byte block.
     - `_save_sync` runs a full `_copy_session_data()` JSON roundtrip that `_write_replacement` immediately discards with `del new_data` (`line 445`).
     - `_mutate_sync` opens a new SQLite connection, decrypts all 4 domains, re-serializes all domains to JSON, and runs 5+ full JSON roundtrips.
     - `_CachedSessionStorage.load()` runs `deserialize_session_data(serialize_session_data(data))` on every internal read.
     - `UpdateManager` reloads and rewrites the entire session on *every* incoming update (`test_callback_only_delivery_exceeds_queue_capacity[raise-1000]` took `7.14 s` alone).
     - Passing a `SessionRecord`-shaped `Mapping` returned by `load()` back to `save()`/`mutate()` collapses all 4 domains into one `"payload"` row.
  3. **Unguarded observability allocations** (`connection/transport.py:802-819`, `connection/sender.py:1468-1486`, `client.py:3700-3730`, `observability.py:289-290, 328, 370-405`): allocates `attributes` dicts and calls `perf_counter()` per packet even when logging/metrics are off; `transport.py:818` double-redacts fields (`safe_repr(fields)` + `**fields`); `_windows_rss_bytes()` recreates a `ctypes.Structure` subclass and reloads `WinDLL` on every call.
- **Effort:** M | **Risk:** LOW–MED | **Confidence:** HIGH

---

## Benchmark Methodology Bugs

### [BENCH-01] Benchmark methodology bugs producing misleading numbers

- **Evidence:**
  - `tools/bench/benchmark_native_fallback_crypto.py:217-227, 446-447` — for `mtproto_derive_aes_key_iv`, native precomputes `msg_key` once outside the timed loop while the Python lambda recomputes `python_impl.mtproto_message_key(auth_key, padded_payload, True)` (a 16 KiB SHA-256 = `0.014 ms`) on every iteration, manufacturing a fake **17.62x** speedup (measured live above). Also runs all fallback iterations before all native iterations with no interleaving.
  - `tools/bench/benchmark_acceptance.py:424-436` — `_generic_tl_roundtrip` serializes outside the loop (measuring decode only) on `HelpGetNearestDc()`, a 0-field 4-byte constructor.
  - `tools/bench/benchmark_transport_framing.py:345-355` — `_legacy_encoded_stream` emits zero random padding for `tcp_padded_intermediate`.
  - `tools/bench/benchmark_media_scheduler.py:66-92, 155-159` and `tools/ci_summary.py:130-131` — reports `"throughput_bytes_per_second"` (GiB/s) for a loop calling `acquire(512 KiB); await asyncio.sleep(0); release()` without touching any bytes.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Precompute `msg_key` outside both lambdas and interleave iterations; encode+decode a multi-field TL object inside `_generic_tl_roundtrip`; add deterministic 0..15-byte padding for `tcp_padded_intermediate`; report permits/sec instead of MiB/s in `benchmark_media_scheduler.py`.
