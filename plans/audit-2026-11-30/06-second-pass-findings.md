# 06 — Second-Pass Findings (Claude Opus 5.5)

Back to [Audit Index](./README.md).

- **Audited commit:** `52e778734` (the Gemini audit commit, whose source tree is identical to `c25206e44`)
- **Method:** Measured reproductions on CPython `3.14.7` (`.venv`, Windows x64, native module built in `src/`), loopback `Client` ↔ `tools/bench/fake_mtproto.FakeMTProtoServer` round trips, `cProfile`, micro-benchmarks, and spec checks against `core.telegram.org`. Scratch scripts are kept outside the repo, in the Copilot session-state folder.
- **Status:** Written incrementally. Subagent raw findings (unvetted) are in [`second-pass-raw/`](./second-pass-raw/). Only items in this file were checked by hand.

## Baseline measurements (new)

| Measurement | Result | Notes |
| --- | --- | --- |
| Sequential `HelpGetNearestDc` round trip, loopback fake, stock `asyncio.run` | **1.05–1.15 ms/RPC** | Client and fake server share one process and loop |
| Same, via `miniproto.event_loop.run` (winloop) | **0.50 ms/RPC** | The event-loop choice alone halves the latency. Keep `event_loop.run` in all examples |
| 500 concurrent invokes (`asyncio.gather`) | 0.38–0.50 ms/RPC amortized | No container batching benefit visible at this size |
| 2,000 concurrent invokes | **`PendingRpcLimitExceeded`** at 512 | Fail-fast by design (`docs/development.md:230`), see [O2-05](#o2-05-pendingrpclimitexceeded-is-undocumented-on-the-public-api-surface) |
| Replay-window `validate_incoming` + `_commit_incoming_batch` per incoming packet | 45 µs at 2k entries → 350 µs at 8k → **550–885 µs at the 8,192 cap** | See [O2-01](#o2-01-replay-window-bookkeeping-costs-up-to-09-ms-per-incoming-packet-once-the-window-fills) |
| TL scalar decode (`crypto.native.tl_decode_uint`) | 187 ns (`bytes`, Rust FFI), **469 ns (`memoryview`, Python fallback)**, vs 81 ns for `struct.Struct.unpack_from` | See [O2-03](#o2-03-tl-scalar-decode-wrappers-are-26x-slower-than-plain-struct-and-memoryview-input-silently-takes-the-python-fallback) |

## Findings

### [O2-01] Replay-window bookkeeping costs up to 0.9 ms per incoming packet once the window fills

*Upgrades Gemini's PERF-06.1 from "Med-High / Code" to **High / Measured**.*

- **Evidence:**
  - `src/miniproto/connection/sender.py:904` calls `self.state._incoming_replay_window()` once per received packet.
  - `src/miniproto/mtproto/state.py:31` runs `min(retained, default=None)` over all retained IDs (`O(N)`) to build that window.
  - `src/miniproto/mtproto/state.py:238-241` runs `heapq.nsmallest(excess, self._seen_msg_ids)` (`O(N)`) on every commit once `len > duplicate_window` (8,192). After the window fills, that is every packet.
- **Measured:** isolated `validate_incoming` + `_commit_incoming_batch` costs 44.8 µs/packet at 2,000 entries, 127 µs at 4,000, 220 µs at 6,000, 350 µs at 8,000 and **550–885 µs at the 8,192 cap**. In the loopback profile, `builtins.min` was the single largest self-time entry (0.179 s of 1.698 s total).
- **Impact:** Every long-lived connection reaches the cap after 8,192 incoming messages. RPC results, updates and service messages all count, so a bot in active groups gets there within minutes. From then on, replay bookkeeping alone caps one connection at roughly 1,100–1,800 incoming packets per second of CPU and adds about 0.6 ms of event-loop blocking per packet. For a performance-first library this is the largest per-packet cost found on the receive path.
- **Effort:** S | **Risk:** LOW (replay semantics stay the same, only the data structure changes) | **Confidence:** HIGH
- **Fix sketch:** Keep a min-heap (or a sorted `collections.deque`, since server `msg_id`s are nearly monotonic) next to `_seen_msg_ids`. The floor becomes `heap[0]` and eviction becomes `heappop` (`O(log N)`). Add a micro-benchmark gate in `tools/bench/benchmark_runtime_paths.py` at window sizes 0, 4k and 8,192 so the regression cannot return.

### [O2-02] `MTProtoState.record_incoming` is dead in production and has different semantics from the live path, yet it is what the tests exercise

- **Evidence:**
  - `src/miniproto/mtproto/state.py:242-262` (`record_incoming`) has **no callers in `src/` or `tools/`**. Production uses `validate_incoming` + `_commit_incoming_batch` (`sender.py:904-934`).
  - Its semantics differ from the live path:
    - It evicts by insertion order (`popitem(last=False)`), while production evicts the numerically smallest ID (`nsmallest`).
    - It calls `observe_server_msg_id` and overwrites `time_offset` on **every** message, while production only sets it on the first trusted message.
    - It skips parity, session and time-window validation.
  - `tests/test_transport_runtime.py:535-545` asserts replay and eviction behaviour through `record_incoming`. `tests/test_transport_runtime.py:3273` seeds sender state through it.
- **Impact:** The replay-eviction tests pass while testing an eviction policy that production does not use. A regression in the real `_commit_incoming_batch` eviction would go unnoticed. It is also a trap for contributors, who will reasonably assume `record_incoming` is the canonical API.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Delete `record_incoming`. Rewrite the two tests to drive `validate_incoming` + `commit_incoming`, and assert that the smallest ID (not the oldest inserted) is evicted when an out-of-order ID arrives.

### [O2-03] TL scalar decode wrappers are 2–6x slower than plain `struct`, and `memoryview` input silently takes the Python fallback

*Complements Gemini's PERF-05.2 (int128/int256 and encode side) and DEBT-01 (bypassed encode exports).*

- **Evidence:**
  - `src/miniproto/crypto/native.py:1179-1191` (`tl_decode_uint`), with the same pattern for `tl_decode_int`/`tl_decode_long`/etc., dispatches through `_tl_decode_impl(data)`.
  - `src/miniproto/crypto/native.py:1421-1429` (`_tl_decode_impl`) returns the Rust module only for `bytes` and **`_native_fallback` for `memoryview`/`bytearray`**.
  - The fallback goes through `_native_fallback.tl_decode_uint` → `_checked_offset` → `_read` → `struct.unpack_from` (`_native_fallback.py:441, 852, 864`). That is five Python frames per 4-byte read.
  - The receive path passes `memoryview` slices. In the loopback profile, 2,500 RPCs made 16,533 `tl_decode_uint` calls, all of them through the Python fallback.
- **Measured:** 469 ns per call (`memoryview`), 187 ns (`bytes` → Rust FFI), **81 ns** for `struct.Struct("<I").unpack_from(mv, off)`. `tl_decode_long(memoryview)` costs 495 ns.
- **Impact:** Every service message, container item and RPC result header pays this overhead several times. FFI does not pay off for 4- and 8-byte reads: even the "native" path is 2.3x slower than `struct`. The current dispatch also makes performance depend on whether a caller passed `bytes` or a `memoryview`, which is invisible to users.
- **Effort:** S | **Risk:** LOW (`struct.error` → `ValueError` mapping must be preserved, `tests/test_native_parity.py` covers it) | **Confidence:** HIGH
- **Fix sketch:** Implement the scalar `tl_decode_*`/`tl_encode_*` wrappers directly with module-level precompiled `struct.Struct` objects and an explicit bounds check, for every buffer type. Keep Rust only for bulk work (vectors, bytes/strings, fast-path objects, crypto). Then drop the scalar `#[pyfunction]`s from Rust (this extends DEBT-01).

### [O2-04] Quick-ACK token: BUG-01 confirmed against the spec text

- **Evidence:** `src/miniproto/_native_fallback.py:84` hashes `auth_key[88:120] + encrypted_packet[24:]`, which is the **ciphertext** after the 24-byte `auth_key_id`/`msg_key` header. The spec's quick-ACK section ([mtproto-transports#quick-ack](https://core.telegram.org/mtproto/mtproto-transports#quick-ack)) says "the encrypted portion of the payload". That wording is ambiguous, but the spec then clarifies it as "the same hash generated when computing the message key, except that instead of taking the middle 128 bits, the first 32 bits are taken". `msg_key_large` is `SHA256(auth_key[88+x:120+x] + plaintext + padding)`, so the token must come from the padded **plaintext**.
- **Verdict on prior audit:** BUG-01 **CONFIRMED** at the code level. `tools/bench/fake_mtproto.py:180` derives server-side tokens with the same `quick_ack_token()`, so every offline quick-ACK test is self-consistent and cannot detect the bug.
- **Fix sketch (refined):** Return `msg_key_large[0:4]` from the encoder. Rust `mtproto_encode_message_raw` already computes `msg_key_large`, so returning the 4 bytes avoids a second SHA-256 over the whole packet. That makes quick-ACK free instead of costing one extra full-packet hash per send.

### [O2-05] `PendingRpcLimitExceeded` is undocumented on the public API surface

- **Evidence:** `src/miniproto/connection/sender.py:1232-1235` raises immediately once 512 RPCs are pending. The public `Client.invoke` docstring "Raises" section (`src/miniproto/client.py:1665-1671`) does not list `PendingRpcLimitExceeded`. `ClientConfig.max_pending_rpcs` is documented only as "Maximum concurrently pending RPCs" (`src/miniproto/config.py:100`). The fail-fast contract is spelled out only in the internals page `docs/development.md:230`.
- **Repro:** `asyncio.gather(*(client.invoke(HelpGetNearestDc()) for _ in range(2000)))` → `PendingRpcLimitExceeded: sender already has 512 pending RPCs`.
- **Impact:** Users who fan out with `gather` hit a hard error, where they might have expected backpressure, and find no mention of it in the API reference.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Document the error in the `invoke`, `send_message` and other public docstrings and in `ClientConfig`. Optionally add `ClientConfig.pending_rpc_overflow: Literal["raise", "wait"]`, implemented as an `asyncio.Semaphore`, for callers who want backpressure.

## Prior-audit corrections (checked directly)

- **BUG-01 (quick-ACK):** CONFIRMED, see O2-04.
- **PERF-06.1 (replay window):** CONFIRMED and **understated**, see O2-01 for the measurements.
- **"`asyncio.gather` of 600 invokes" / backpressure:** not a bug. Fail-fast is the documented design (`docs/development.md:230`). Only the public-docs gap (O2-05) is a finding.


## Recovered subagent raw findings (unvetted)

The original status above describes the findings written by the lead reviewer before these raw reports were appended.

# A2 raw findings (unvetted) — auth, sessions, storage

## Findings

## Prior-audit corrections

## Not covered

# C2 raw findings (unvetted) — client, invoke, errors, config

## Findings

Audited tree: `52e778734`. Python: `.venv` (CPython 3.14), `PYTHONPATH=src;.`.

### [C2-01] `_innermost_request` follows string `query` fields: request named `"str"`, wrong retry class, shared flood-wait key
- **Evidence:** `src/miniproto/invoke.py:724-735` follows `getattr(current, "query")` until it is `None`, without checking that the value is a TL function. `messages.getInlineBotResults.query`, `channels.searchPosts.query`, `channels.checkSearchPostsFlood.query` and `toncenter.performApiRequest.query` are plain `str` fields. The innermost "request" becomes the search string, so `method_name_for_request` (`invoke.py:452-459`) returns `"str"` and `is_retryable_request` (`invoke.py:308`) classifies `type(str)`.
- **Repro:** `method_name_for_request(MessagesGetInlineBotResults(..., query="cats"))` → `"str"`, `is_retryable_request(...)` → `False` (the class itself classifies `True`, it is a `messages.get*`). `MethodFloodWaitCache.remember(inline_req, FLOOD_WAIT_120)` then makes `cache.get(ChannelsCheckSearchPostsFlood(query="x"))` return a `FloodWait`.
- **Impact:** (1) A `FLOOD_WAIT` on inline queries (common for inline bots) blocks `channels.searchPosts`/`checkSearchPostsFlood`/`toncenter.*` client-side for the full wait, and the reverse. Each such method's cached wait also overwrites the others'. (2) `getInlineBotResults` and `checkSearchPostsFlood` lose transport/timeout replay. (3) `rpc.invoke` logs and `rpc.duration`/`rpc.errors` metrics get `request="str"`, so dashboards can't see these methods.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Only unwrap envelope types: `while type(cur).QUALNAME in _ENVELOPES: cur = cur.query` (a frozenset including `invokeWithLayer`, `initConnection`, `invokeWith*`). That is also cheaper than generic `getattr` on every call. Add a test with `MessagesGetInlineBotResults`.

### [C2-02] `PASSWORD_REQUIRED` (Telegram Passport, 400) is classified as the login `PasswordRequired` with code forced to 401
- **Evidence:** `src/miniproto/errors.py:665-677` reuses any existing global with the generated class name (`if class_name in globals()`). `_error_class_name("PASSWORD_REQUIRED")` is `"PasswordRequired"`, the hand-written 2FA-login class (`errors.py:338-358`, hard-coded `code=401`). `_instantiate_error_class` (`errors.py:631-632`) then drops the server code. `raw/errors.py` describes `PASSWORD_REQUIRED` (400) as "A 2FA password must be configured to use Telegram Passport". That is a different condition from `SESSION_PASSWORD_NEEDED`.
- **Repro:** `classify_rpc_error(RpcError("PASSWORD_REQUIRED", code=400))` → `miniproto.errors.PasswordRequired`, `.code == 401`, base `AuthError`, `RPC_ERROR_NAME` missing.
- **Impact:** Login flows or user code doing `except PasswordRequired:` (the documented "ask for 2FA" signal) take the 2FA branch on a Passport/settings error and report the wrong status code. The same `globals()` reuse also silently merges 6 template pairs into one class with one `RPC_ERROR_NAME`, e.g. `ALLOW_PAYMENT_REQUIRED` and `ALLOW_PAYMENT_REQUIRED_%d`. `AllowPaymentRequired` for `ALLOW_PAYMENT_REQUIRED_25` exposes no parsed `value`, so callers must re-parse the stars amount. The others are `AUTH_RESTART`, `EMAIL_UNCONFIRMED`, and `FILE_REFERENCE_*`, which BUG-08.1 already covers.
- **Effort:** S | **Risk:** LOW (rename, alpha) | **Confidence:** HIGH
- **Fix sketch:** Have the generator refuse collisions with hand-written classes (suffix such as `PassportPasswordRequired`, or add `RpcError` to the name). Keep `(template → class)` distinct per template. Expose the parsed `%d` value as `.value` on every generated `%d` class.

### [C2-03] Transport `-429` becomes a 0-second `FloodWait`: sender goes fatal, `invoke` replays non-idempotent requests instantly, ignoring `retry=False`
- **Evidence:** `src/miniproto/connection/transport.py:797-798` raises `TransportFlood(0, ...)`, which is a `FloodWait` (`errors.py:496`), not a `TransportError`. In `sender._receive_loop` (`connection/sender.py:801-828`) it skips the reconnect/ambiguity branch. It lands in `except Exception`, which sets `_fatal_error`, fails **every** pending request with the raw `TransportFlood`, and closes the transport. Unsafe requests are not wrapped in `AmbiguousRpcResult` as they are on the `TransportError` path (`sender.py:1207-1219`). Then `Client._invoke_via_sender`'s `except FloodWait` branch (`client.py:1835-1872`) computes `should_sleep_for_flood_wait(0, threshold)`, which is `True` for any non-`None` threshold, **including `0`**. It sleeps 0 s and loops, with no `retryable` check, up to `max_request_retries` times. Each loop goes through `ensure_sender()` and opens a fresh connection.
- **Repro:** The predecessor's `transport_flood.py` (fake sender raising `TransportFlood`, `flood_sleep_threshold=5`, `max_request_retries=2`) shows that `invoke(MessagesDeleteMessages(revoke=True, id=(1,)), retry=False)` → **3** `sender.request` calls, then `TransportFlood`. The same fake returning a normal RPC error → 1 call.
- **Impact:** (1) Telegram sends `-429` when too many connections come from one IP or a transport flood occurs ([mtproto-transports#transport-errors](https://core.telegram.org/mtproto/mtproto-transports#transport-errors)). The client reacts by reconnecting and resending immediately, with 0 s backoff, from every concurrent caller. That makes the flood worse and risks an IP ban. (2) In-flight non-idempotent writes (`deleteMessages`, payments, `forwardMessages`) are replayed after an ambiguous connection loss even with `retry=False`, which defeats the `AmbiguousRpcResult` design. (3) The `config.py:101` docstring says "`0` surfaces positive waits without sleeping", but zero-second waits *are* auto-retried. Media lanes pass threshold `0` (`client.py:1870` comment).
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH (code path); MED (real-server frequency)
- **Fix sketch:** Make `TransportFlood` a `TransportError` subclass, or handle it before the `FloodWait` branch: apply `AmbiguousRpcResult` for unsafe pending requests in the sender, and in `invoke` retry only when `retryable`, with exponential backoff and jitter (for example 1 s, 2 s, 4 s), never 0. Separately, reject `seconds == 0` waits from `should_sleep_for_flood_wait` when `threshold == 0`, or fix the doc.

### [C2-04] `RpcError` family cannot be pickled or copied faithfully and is unhashable
- **Evidence:** `src/miniproto/errors.py:78-83` makes `RpcError` a `@dataclass(slots=True)` subclass of `Exception`. `BaseException.__reduce__` rebuilds from `self.args`, which is only the redacted message, plus `__dict__`. The slot fields `message`, `code`, `request` and `context` are lost. Subclasses whose `__init__` has a different positional signature are rebuilt incorrectly. `dataclass(eq=True)` also sets `__hash__ = None`.
- **Repro (`pickle_errors.py`):** `pickle.loads(pickle.dumps(RpcError("USERNAME_INVALID", code=400))).code` → `None`. A pickled `PHONE_MIGRATE_4` comes back with `message == "MIGRATE_MIGRATE_PHONE_MIGRATE_4"`. A pickled `FLOOD_WAIT_30` comes back with `message == "flood wait for FLOOD_WAIT_30 seconds"`. `ResultTypeMismatch` → `TypeError: __init__() missing 1 required positional argument: 'actual'` for both `pickle` and `copy.copy`. `hash(FloodWait(...))` → `TypeError: unhashable type`. `RpcError("A", code=1) == RpcError("A", code=1)` → `True`, so distinct raises compare equal.
- **Impact:** Errors that cross `ProcessPoolExecutor`/`multiprocessing`/task-queue boundaries lose `code`, `seconds` and `dc_id`, or fail to deserialize at all, which typically surfaces as a `BrokenProcessPool` or a pickling error inside the worker framework. Unhashable exceptions break `set`/`WeakSet`/`functools.cache`-style dedupe that error trackers and retry libraries use. Value equality on exceptions is surprising.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Drop `@dataclass` from `RpcError` and use a plain `__slots__` class with an explicit `__init__`. Define `__reduce__` returning `(_rebuild_rpc_error, (type(self), self.__dict__ | slots))`, or store the constructor kwargs. Keep identity `__eq__`/`__hash__`. Add one parametrised pickle round-trip test over `FloodWait`, `DatacenterMigration`, `ResultTypeMismatch` and a generated class.
## Prior-audit corrections

## Not covered

# M2 raw findings (unvetted) — media

## Findings

### [M2-01] Launch stagger delays the FIRST request by 50 ms and serialises a ~200 ms ramp into every multi-part download (dominant in-memory cost; small files 2x slower)
- Evidence: `src/miniproto/media/download.py:84-86` (`_STAGGER_INITIAL_DELAY=0.05`, decay 0.8), `:888-893` `_DownloadDelayGate.wait` sleeps `self._delay` *before* decaying, so the first ever launch sleeps 50 ms; `:1258-1262` pacer is created whenever `concurrency>1` (default 6) regardless of file size; `:1376-1377` `fill_window` awaits the pacer inline, so ramp sleeps are serial (50+40+32+25.6+... ms) and no completed part is drained meanwhile. Verified by measurement (scratch `D-media\bench_latency.py`, 5 reps, `Loop`/winloop):
  | case | default med | stagger ramp=0 med | `launch_stagger=False` med | 1st request sent at |
  |---|---|---|---|---|
  | 200 KB, RTT 0 | 149.8 ms | 0.5 ms | 0.2 ms | 65 ms vs 0.1 ms |
  | 2 MiB, RTT 0 | 184.1 ms | 3.6 ms | 4.0 ms | 61 ms |
  | 8 MiB, RTT 0 | 329.8 ms | 22.1 ms | 20.7 ms | 60 ms |
  | 200 KB, RTT 80 ms | 217.0 ms | 99.1 ms | 101.0 ms | 56 ms |
  | 2 MiB, RTT 80 ms, 8 MiB/s/stream | 329.6 ms | 149.0 ms | 151.6 ms | 59 ms |
  | 64 MiB, RTT 80 ms, 8 MiB/s/stream | 2726 ms (min 2693) | 2530 ms | 2529 ms (min 2474) | 58 ms |
- Impact: every photo/thumbnail/small document download pays +50 ms TTFB and up to ~+200 ms total even when only 3 requests are needed; at realistic RTT small files are ~2.2x slower. Large files lose a fixed ~200 ms (~7% at 64 MiB in this model).
- Effort: S | Risk: LOW-MED (flood behaviour; mtcute-inspired) | Confidence: HIGH
- Fix sketch: first launch never waits (`delay` applied *after* first launch, or start at 0 and only arm the ramp after a FLOOD_WAIT, which `on_flood()` already does via `reset()`); skip the pacer entirely when the planned part count ≤ concurrency; never sleep inside `fill_window` while completed tasks are waiting (schedule launches via a timer task instead of awaiting inline).
- Repro: `$env:PYTHONPATH='src;.'; .venv\Scripts\python.exe <scratch>\D-media\bench_latency.py`.

### [M2-02] Non-precise tail planning fragments the last MiB into up to 9 power-of-two requests instead of one over-fetching request
- Evidence: `src/miniproto/media/download.py:761-782` `_legal_request_limit` returns `1 << (allowed.bit_length()-1)` (round *down*), and `fill_window` (`:1358-1363`) caps `target` by `remaining`. Verified (scratch `frag.py`, `launch_stagger=False`): size 200000 → `[(0,131072),(131072,65536),(196608,4096)]`; size 1044480 → 8 requests `524288,262144,131072,65536,32768,16384,8192,4096`; size 3145727 → 13 requests (8 of them for the last 512 KiB). `api/files` permits a limit beyond EOF (server returns the short remainder), and the code already trims via `expect_limit`/`_validate_concurrent_payload`.
- Impact: up to 8 extra RPCs per file, each consuming a stagger slot (M2-01: +208 ms for a 1044480-byte file), a scheduler grant and an RTT if not overlapped; worst for photos/thumbs/small docs, which are the most frequent downloads.
- Effort: S | Risk: LOW | Confidence: HIGH
- Fix sketch: when `remaining < target`, choose `limit = min(part_size_pow2, boundary_room_pow2, 1 << (remaining-1).bit_length())` (round *up*) and keep `expect_limit = remaining`; the offset alignment rule (`offset % limit == 0` is NOT required; only `offset % 4096`, `limit % 4096`, `1048576 % limit`, no 1 MiB crossing) still holds since the rounded-up limit is ≤ `boundary_room` when `boundary_room` is itself a power of two (always true for 4 KiB-aligned offsets inside a MiB only when offset%limit==0 — must check `offset % MiB + limit <= MiB`).
- Repro: scratch `D-media\frag.py`.
## Prior-audit corrections

- **PERF-02 (stagger root cause) — partly wrong attribution.** Re-ran the predecessor's `bench_stagger.py` (8 MiB, 512 KiB parts, 7 reps) on winloop and Proactor: default 345/342 ms; floor forced to 0 (ramp kept) 326/333 ms; ramp removed, floor 3 ms kept 170/150 ms; `launch_stagger=False` 40/25 ms. So the gap is the stagger, but it is the 50 ms→decaying **ramp** (≈230 ms requested, ≈325 ms actual incl. Windows timer rounding), not the 3 ms floor, that dominates the 8 MiB benchmark; the floor only matters (≈+7%) on long transfers on Windows (each 3 ms sleep measured 13–17 ms). Also, PERF-02's "primary root cause of the ~3x real-world deficit" is not supported for large files: with an 80 ms RTT/8 MiB/s-per-stream model, a 64 MiB download is only 7% slower with stagger (2726 vs 2529 ms). The stagger mostly hurts small/medium files (see M2-01). Residual 20–40 ms vs 11.7 ms upload is not explained by stagger.
## Not covered

# Q2 raw findings (unvetted) — tests, tooling, CI, packaging

## Suite run

(pending)

## Findings

### [Q2-01] Release-path jobs holding `id-token: write` run third-party actions on mutable tags; repo has no SHA pinning or allow-list
- **Evidence:** `gh api repos/EDM115/miniproto/actions/permissions` → `allowed_actions: all`, `sha_pinning_required: false`. `publish-release.yml:347-349` (`crates` job, `environment: release`, `id-token: write`) runs `actions-rust-lang/setup-rust-toolchain@v2` before `rust-lang/crates-io-auth-action@v1`; `build-wheels.yml:85,240` runs `PyO3/maturin-action@v1` and `docker/setup-qemu-action@v4` in jobs with `id-token: write` + `attestations: write`; `pullfrog.yml:20-32` runs `pullfrog/pullfrog@v0` (pre-1.0 third-party agent) with `id-token: write`.
- **Impact:** A retagged/compromised third-party action can mint a crates.io publish token (OIDC) or forge build attestations that `publish-release.yml` then trusts. AGENTS.md's major-tag rule makes SHA pinning a non-option, so the mitigation must be elsewhere.
- **Effort:** S | **Risk:** LOW | **Confidence:** MED (impact depends on upstream compromise)
- **Fix sketch:** Keep major tags (AGENTS.md) but set repo "Allow select actions" to the ~12 owners used; move `setup-rust-toolchain` out of the `crates` job (cargo is preinstalled on `ubuntu-24.04`; `rustup toolchain install 1.100.1` is one line); give `pullfrog` its own job-level justification or drop `id-token`.

### [Q2-02] `release` environment has no required reviewer; master is unprotected
- **Evidence:** `gh api .../environments` → `release` has only `branch_policy` (master); `gh api .../branches/master/protection` → 404 "Branch not protected". `publish-release.yml:211,341,396,473` gate on `environment: release`.
- **Impact:** The environment gate only checks the branch name. Anyone (or any token/agent, e.g. Pullfrog with write-scoped app tokens) able to push to the unprotected `master` and dispatch can publish to PyPI/crates.io with no human approval step. Single-maintainer repo, so practical risk is account/token compromise, not insiders.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Add a required reviewer (self, with "prevent self-review" off) or a wait timer to `release`; add a master ruleset (no force-push, no deletion).

### [Q2-03] `pullfrog.yml`: dispatch-only agent with OIDC, free-text prompt; fine on injection, unclear purpose
- **Evidence:** `.github/workflows/pullfrog.yml:5-32` — trigger `workflow_dispatch` only (no `pull_request_target`/`issue_comment`), `permissions: id-token: write, contents: read`, no secrets passed; `inputs.prompt` is passed via `with:` (not `run:`) so no script injection; `run-name: ${{ inputs.name }}` is display-only.
- **Impact:** Low. The `id-token: write` lets Pullfrog's backend exchange OIDC for its GitHub App installation token, so effective permissions are the app's (likely contents/PR write), not the `contents: read` shown. Not documented in `CONTRIBUTING.md`.
- **Effort:** S | **Risk:** LOW | **Confidence:** MED
- **Fix sketch:** Document what the app can write, or delete the workflow if unused (`gh run list -w pullfrog.yml`).

### [Q2-04] `docs.yml` deploys gh-pages from any dispatched branch
- **Evidence:** `.github/workflows/docs.yml:64` — `deploy` runs when `github.event_name == 'workflow_dispatch'` regardless of `github.ref`; it has `contents: write` and no `environment:` (the existing `github-pages` environment with a `gh-pages` branch policy is unused).
- **Impact:** Dispatching from a feature branch publishes unreviewed docs to the live site. Owner-only, so a footgun, not an exploit.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** `if: github.ref == 'refs/heads/master'` for both triggers.

## Prior-audit corrections

- **SEC-01 — OVERSTATED (Critical → Low).** Free `string` inputs: `file_id`, `size`, `dc_id`, `repeat`, `peer` (`live-media-bench.yml:36-55`, no `type:`); `mode`/`runner`/`matrix_profile`/`actor`/`operation` are `choice`. The interpolation is real (`:109, 117, 122-126, 139-145`, plus `dc_id` in the file path at `:109`, so `../` reaches outside `.tmp`). But `workflow_dispatch` needs write access, the repo has exactly one collaborator (`EDM115`), and the job has no `environment:`, so anyone who can dispatch can already push a branch workflow that reads the same 13 secrets. The injection gives no privilege. The real problem is robustness: a `"` or `$(` in a file ID breaks or changes the script. Keep the fix (read from `$env:`, validate integers) as hygiene.

## Not covered

# R2 raw findings (unvetted) — Rust, TL, codegen

## Findings

## Prior-audit corrections

## Not covered

# T2 raw findings (unvetted) — connection/MTProto layer

## Findings

## Prior-audit corrections

## Not covered

# U2 raw findings (unvetted) — updates, peers, messages

Scope: `updates/{manager,state}.py`, `peers.py`, `session/peer_{merge,aliases}.py`, `messages.py`, message/peer methods in `client.py`. Python `.venv` 3.14, `PYTHONPATH=src;.`. Scratch repros live in the session-state `scratch\E-updates-peers\` folder (`repro1.py`, `repro_backpressure.py`, `repro2.py`). Spec quotes are from https://core.telegram.org/api/updates fetched 2026-11-30.

## Prior-audit corrections

### BUG-02 (UpdateManager)
- **Channel `pts=0` for never-seen channels: CONFIRMED (spec-checked).** Spec: "the initial channel state can be obtained from the dialog constructor when fetching dialogs, from the full channel info, or it can be received as an updateChannelTooLong update". Telethon/grammers accept the first update of an unknown box and adopt its `pts`. `_channel_pts_gaps` (`manager.py:658-662`) treats `expected_pts == 0 and pts > pts_count` as a gap. Without an access hash the unit is dropped (`manager.py:389-399`, `continue`). With one, `getChannelDifference(pts=0)` is sent (`manager.py:470-474`). Both are wrong.
- **`start()` not calling `sync_state()`: CONFIRMED but MIS-SCOPED.** `sync_state()` runs after `sign_in_phone`/`sign_in_bot` (`client.py:603,655,683`) and for imported sessions (`client.py:598`), so a *freshly logged-in* account does get `getState`. The real spec violation is broader: the spec says "On startup, only updates.getDifference should be called, to fetch updates received while the client was offline". `connect()` never calls `getDifference` for an already-authorized session (and opens no socket at all, see U2-01). Offline updates are fetched only by accident, when the first live update shows a gap.
- **Drainer death on transient error: CONFIRMED and UNDERSTATED.** Also dies on `asyncio.QueueFull` with the *default* config when nobody iterates (see U2-02), and the death cascades into `_receive_dispatch_loop` (`client.py:2268`), which then stops reading pushed messages.
- **`_raw_update_key` type prefix: CONFIRMED** (`manager.py:1084`). Note it matters less than claimed for `UpdateShortMessage` vs `UpdateNewMessage`: the pts check (`manager.py:589`) already drops a re-delivered event whose pts is `<=` local. The key only saves `pts_count == 0` events, which hash the full payload *including the type name*.
- **Raw `NewMessage.message.media`: CONFIRMED** (`manager.py:952`, `media=raw_message.media`). `messages.py:192` uses `media_from_raw()`; updates do not. `Message.entities` is also left `()` for updates.
- **`UpdatesDifferenceTooLong` leaves seq/qts/date stale: CONFIRMED, plus one more spec gap.** Spec: "clients have to handle this by re-fetching the latest state for that message box and re-start fetching updates from that state". `_recover_gap` returns after `DifferenceTooLong` (`manager.py:436`) without another `getDifference` from the new `pts`, so whatever lies between the new `pts` and now is not fetched until the next gap.

### BUG-09.5 (messages)
- **`"```hello"` → `'`hello'`: CONFIRMED** (`messages.py:163-167`). An unclosed ```` ``` ```` makes the function `return None` (not `continue`), then the next iteration matches `` `` `` (two backticks, empty content) and silently drops them.
- **`"***bold***"` → `'*bold*'` with bold on `'*bold'`: CONFIRMED.** Telegram's own clients and Bot API MarkdownV2 differ here, but the output is clearly wrong.
- **`message_from_send_result` not correlating `UpdateMessageID`: OVERSTATED for `send_message`** (one message per call, so the first `UpdateNewMessage` *is* the sent one) but **CONFIRMED for scheduled sends**: with `schedule_date`, Telegram replies `updateMessageID` + `updateNewScheduledMessage`. `_find_message_result` (`messages.py:213-240`) does not know `UpdateNewScheduledMessage`, so the result is the ID-`0` fallback. See U2-08.

## Findings


## Not covered

## Recovered observations from interrupted subagent transcripts (unvetted)

These are verbatim excerpts from intermediate session messages, including tentative observations and questions. The subagents were interrupted before completing their reports.

### audit-auth-session

**Session event 2053:**

I'm weighing whether the v1 bypass is really a separate issue: an attacker would need an existing valid v1 envelope encrypted under the same key, which they can't create themselves, so I'm leaning toward calling it overstated. The underlying finding is that envelopes have no freshness or DB binding at all, and v2 rollback is just as exploitable. I'm also checking the fixed KDF salt, which only matters for precomputation if the key material is weak.

**Session event 1455:**

I'm noting that the validate_public_value check on srp_a passes. The prior audit's concern about srp_B length looks overstated, since a B with 8 or more leading zero bytes has roughly a 2^-64 chance, so it's effectively a non-issue. I still want to check whether B below 2^(2048-64) needs separate handling, and how password normalization is done on the client side.

**Session event 3229:**

I've confirmed the key exchange's time_offset never reaches the MTProtoState, which starts at 0.0 with time_trusted false. So a machine with a badly skewed clock gets rejected on its first encrypted request with a bad_msg_notification, and the sender then resyncs from that response, at the cost of one extra round trip.

**Session event 3503:**

I'm checking the spec's stated Miller-Rabin rounds against SEC-04. Telegram explicitly accepts 15 rounds as a starting point, with a known prime checked first, so the claim that it's too low compared with NIST's 40–64 looks overstated.

**Session event 3503:**

The DH prime arrives inside the server's encrypted answer, and that answer is tied to new_nonce, which only the real server or whoever holds Telegram's RSA key can produce. So Miller-Rabin rounds don't really bear on MitM resistance; the parameter checks mainly guard against a compromised server, which already sees the plaintext for cloud chats. I also don't see the cache-eviction concern holding up: only one prime gets supplied per handshake. The event-loop cost is real but small, roughly 30–60ms and only when the prime changes, so I'd call that overstated too.

**Session event 4024:**

I'm going through the bootstrap path now and noticing a possible race: ensure_auth_key writes the new key without checking whether another client already stored one. If two clients share the same storage and both start with no key, the last write wins, and each client may be holding a key that isn't the one on disk. That should resolve itself on restart, but it's worth flagging as a low-severity issue.

**Session event 4286:**

I've confirmed that the future_auth_token is stored but never used, and the logout tokens DB with its cap of 20 isn't implemented. The token also probably sits in the session metadata that gets wiped on logout, even though it's meant to persist in its own database. I'm going to check what client.log_out does with storage and grep for "AuthLogOut".

**Session event 4549:**

I've confirmed the R1 finding: the busy timeout default is 5000, so my earlier claim about it was wrong. Next I want to see where redact_text is called, so I'll grep for its usage to check whether it touches exception messages or log lines.

### audit-auth-session-2

**Session event 5422:**

The SEC-04 Miller-Rabin concern looks overstated: the server is authenticated by RSA, so a malicious prime would need Telegram's private key, and the SRP prime comes over that same authenticated session. The stall only bites for unknown primes, since the known prime skips Miller-Rabin and only runs the public-value check. I'm also confirming that the safe-prime check runs on both paths and that the generator congruence conditions for g=2 through g=7 are right.

**Session event 5917:**

I'm checking the scrypt parameters, N=2^14 with r=8 and p=1. That's below the OWASP 2023 minimum of N=2^17, and since the passphrase protects a bearer session that could be brute-forced offline, this looks like a real finding. Breaking changes are acceptable here, so I'm weighing whether to flag it as a security issue.

**Session event 5917:**

I'm noting that N is a header field checked for strict equality, so moving to a stronger value means accepting both the old and new parameters during the transition. That makes this a moderately valuable finding. Next I'll keep going through the native strings.

**Session event 6911:**

I'm checking whether the scrypt key derivation in the session string import blocks the event loop, since it runs synchronously inside an async method. The export path with a passphrase has the same problem, which looks like an event-loop stall similar to SEC-04's PBKDF2 finding. SEC-04 didn't mention scrypt, so this is a new point worth recording.

### audit-client-invoke

**Session event 3562:**

The multi-code list is the real problem here: CHAT_WRITE_FORBIDDEN is a 403 BadRequest, so `except Forbidden` misses it. RANDOM_ID_DUPLICATE is also a BadRequest but returns a 500, so `should_retry_rpc_error` retries it on the code check, which is mostly harmless given dedup. That pattern repeats across 36 names, so I'll mark BUG-08.1 as confirmed but understated.

**Session event 3964:**

Two things are confirmed so far: the `retry=False` deletion replays three times on TransportFlood with no sleep, and a bare "rpc.invoke" gets printed to stderr through logging.lastResort for an expected error when no logging is configured. I'm also going to check whether the `send_message` path prints "rpc.invoke" and "client.send_message" twice, and whether `get_me` Unauthorized prints "client.get_me". Next I want to look at the performance of the hot invoke path, starting a benchmark.

**Session event 4158:**

The client side comes to about 4.4 µs per call without a sink, roughly 45% above the request-plus-decode baseline. Turning on a metrics sink pushes the cost to about 46 µs, so the sink adds around 32 µs per call, about 3.3 times the bare cost. That points at `redact_mapping` running on every metric. Let me see what it does.

**Session event 4281:**

I'm checking the cost of the sensitive-key filter: each key gets scanned against 24 tokens, and each string value gets a regex pass. That's about 20 µs per three-key metric. For a 2 GiB download in 1 MiB parts, which is 2048 parts with a few metrics each, the total comes to roughly 120 ms, which is modest but worth tracking.

**Session event 4396:**

I'm noting that PERF-06.3 covers allocations with logging and metrics off, which is a different issue from what I found: with a sink on, per-metric `redact_mapping` adds about 20 µs and roughly triples invoke cost. Measuring record_metric with no sink gave 0.08 µs and overall client overhead was 4.4 µs, so I can mark PERF-06.3 as checked.

**Session event 4474:**

The import takes about 292 to 368 ms on this Python 3.14.7 setup. Most of that is the event_loop module at 167 ms cumulative, and roughly 127 ms of that is asyncio, which any async app would load anyway. The importlib.metadata part, about 39 ms, is pulled in by event_loop, so PERF-04's attribution to errors looks wrong. The errors module itself is about 39 ms, mostly class creation. The overall range seems plausible for 3.15, but the blame on importlib is off.

### audit-client-invoke-2

**Session event 6739:**

The PERF-04 slowdown is confirmed at roughly 441–707 ms on 3.14.7. I need to correct an earlier detail: `importlib.metadata` is pulled in by event_loop (about 47 ms), not by errors.py. In errors.py, the import path goes through `traceback` and then `_colorize`, which costs about 41 ms. That doesn't fit a direct import, so I'm going to trace why errors.py reaches `traceback` at all.

**Session event 6936:**

The asyncio import is the largest cost at about 141 ms, though it's unavoidable for an async library. The importlib.metadata import at 47 ms looks avoidable if it's made lazy. Logging adds about 60 ms, probably via concurrent.futures, which asyncio pulls in anyway. So the PERF-04 magnitude holds at 441–707 ms, but part of the attribution is off: importlib is not the main culprit.

### audit-media

**Session event 1348:**

The unknown-size path looks like the real concern: with neither a limit nor a total size, concurrency drops to 1, so downloads run one request at a time. I still need to check whether `download_media` passes the size through, since photo sizes usually carry one. I also want to confirm that the early `break` on an empty payload doesn't leave tasks still running for the known-size case.

**Session event 1652:**

I'm looking at how a failed non-resume download over an existing file plays out: the original gets truncated at open, cleanup only restores it to a zero-byte prefix, so the user ends up with an empty file. Writing to a temp `.part` file and atomically replacing on success would avoid that, and it would also keep partial data from being visible mid-download. I'll check the sync I/O on the event loop next, which an earlier note already covers.

**Session event 2384:**

I'm going through the upload progress handling now: the progress callback gets awaited while holding a lock, so a slow callback would stall every part task and keep concurrency slots occupied. Download avoids this by coalescing updates, and I'm checking how upload compares.

**Session event 2698:**

I'm checking whether the foreground transfer can still get a slot: read-ahead prefetches are each counted as separate "large" temporary transfers, so they can fill both large-download slots and leave a foreground transfer stalled, even though priority ordering favors it.

**Session event 3627:**

I'm looking at how the file reference refresh works, and it only succeeds when the media is a raw Message or a Media wrapping one. The trouble is that media built from a raw message ends up holding the MessageMediaDocument wrapper rather than the Message itself, so the stored reference is the wrong object.

**Session event 3682:**

The high-level `Message` isn't the raw `types.Message`, and `download_location_from_media` doesn't seem to handle it, so `client.download_media(msg)` would raise a MediaDownloadError. I want to confirm that with a quick script, and also check what type the NewMessage event's `message` attribute is by grepping `class Message` in types.py.

**Session event 3816:**

I'm noting that refreshing a stale file reference only works when the raw message is passed in, so high-level message downloads have no recovery path. I'm also checking the channel and non-channel refresh branches, which look fine, and that the refresher doesn't cover profile photos or stickers. Next I want to set up a scratch script with a few offline repros covering the hash verification, the resume truncation, the overwrite failure, and this media lookup.

**Session event 3914:**

I've confirmed that miniproto spools unknown-size uploads fully to disk before sending any part, though Telegram supports streaming with file_total_parts=-1. That's a performance issue (latency and disk usage), not a correctness bug. Next I'm moving on to the download section.

**Session event 4248:**

I'm settling on a multi-session comparison where the workers run at concurrency 1, which I'm marking as medium confidence since there's no live network test to back it up. Before going further I want to check the tests for an assertion on that concurrency=1 setting.

### audit-updates-peers

**Session event 1815:**

I've confirmed that RPC results carrying Updates never reach UpdateManager. The `UpdateShortSentMessage` branch in `_iter_update_units` can only be hit through pushed updates, which never arrive, so it's effectively dead code. Next I'll look at `_decode_pushed_payload` around line 3240 in client.py, then finish reading delete_messages and get_history.

**Session event 1859:**

I'm noting that the result of delete_messages, the affectedMessages with its pts and pts_count, isn't being applied to the cursor either, which leaves a gap. The spec says those values have to be applied as described in the updates section, so this is the same finding again. I'm also checking how the peer kind "self" gets handled next.

**Session event 1489:**

I'm looking at how the sleep interacts with the many channels a long-offline account would have: each `updateChannelTooLong` adds another 0.5 seconds while the state lock is held. Since the drainer is blocked during that time, nothing can arrive to fill the gap, so the wait is pure latency that grows with the number of channels.

**Session event 3984:**

The default "raise" policy on the public queue looks like a real problem: once a slow iterator lets 1000 events pile up, the drainer dies with QueueFull and the cursor has already been saved, so those events are lost for good. There's no await-based backpressure option to fall back on. I'll file this as a separate finding, U2, since it happens under the default config. Next I want to check `_message_id_tuple`.

**Session event 3909:**

I'm looking at the event loop's error handling now: a handler exception stops processing, which is documented, but by then the cursor is already persisted, so if one of the recovered events fails, the remaining events in that batch would be lost.

### audit-updates-peers-2

**Session event 5574:**

The persistence cost per update is already known from PERF-06.2. The in-memory O(N) merges on each update, like the full entity merge and the cursor's duplicate tuple copy, are separate CPU-bound costs, so I'll record them as their own perf finding with measurements and note that they complement PERF-06.2. Next I'm turning to client.py to find send_message and related calls.

**Session event 5674:**

I'm noting that send_message's result isn't passed to the update manager, so the pts from my own sends never gets applied. The returned update carries its own pts, and if it's dropped, the next incoming update looks like a gap, which triggers recovery that then returns my sent message as a new incoming one.

**Session event 6031:**

Since updates are always on for the public Client, anyone who never iterates or registers a handler will hit a crash once 1000 updates pile up: the drainer dies and the dispatch loop goes with it. That's a strong finding. I'll write a repro for it now, and I'll also note the dispatch loop lines, since testing the feed through `_receive_dispatch_loop` is harder to set up directly.

**Session event 6242:**

I'm weighing whether the cached minimal user without an access hash is a separate bug from BUG-09.5. The repro holds: `resolve_peer("@alice")` returns that peer and never reaches `resolveUsername`, so the send fails with NotFound. The API notes say min constructors don't carry a usable access hash for inputUser, so the fix is either to fall through to `contacts.resolveUsername` on a username hit with no hash, or to use `inputPeerUserFromMessage`.

**Session event 6774:**

I've confirmed that the documented canonical example receives nothing, since connect never opens a socket, so I'm treating that as a strong finding (U2-01). Next I want to check this against a fake server, though R-lazy already shows the sender as None after connect and iteration, which may be enough. I'll also confirm that `__aenter__` just calls connect.

### audit-rust-tl-codegen

**Session event 3642:**

Native `tl_encode_bytes` rejects bytearray and memoryview, so `codec.encode_bytes` would raise a TypeError when the native module is loaded but work on the fallback. I need to find out whether any callers actually pass those types.

**Session event 3730:**

I'm weighing whether the payload is probably bytes, since that's what reader.read returns. Under the native backend only, passing a bytearray to the raw functions raises a TypeError, even though the generated type hints say bytes. That's a low-to-medium parity gap, but the native.py wrapper annotates tl_encode_bytes as taking BytesLike while the native path rejects bytearray, so the documented contract itself is broken.

**Session event 4163:**

I'm checking BUG-03 now, and the bug does reproduce, but I think its impact is overstated. The library's own transport encodes and feeds on the event-loop thread, so the concurrency only shows up if users share a Transport across threads, which may not be supported. I also note that under GIL builds there's no conflict, since neither side releases the GIL. So the mechanism is confirmed, but the claim that it crashes free-threaded users whenever send and receive run concurrently is too broad.

**Session event 4306:**

The reader only hands back bytes, so the TypeError gap affects only people calling NativeFrameCodec directly. The real issue is public-API parity: encoding a bytearray through codec.encode_bytes, or raw TL objects with bytearray fields. I'll check by building UploadSaveFilePart with a bytearray payload and looking at its serialized output.

### audit-rust-tl-2

**Session event 6282:**

The decode_int path measures 255 ns against 76 ns for the raw FFI call, so roughly two extra Python frames are the cost. The earlier O2-03 note already covered the native wrapper, but codec.py adds yet another layer, making three frames in total, and the generated shards import those codec wrappers directly. I'll extend O2-03 to say generated code should bind to the native function directly, and keep that note brief.

**Session event 6481:**

I've found something notable: the instance has a `__dict__` even though `slots=True` was set. The base classes TLObject and TLConstructor don't define `__slots__`, so instances get a `__dict__` regardless, which means the slots setting isn't saving any memory. I'm now checking whether that dict is created lazily on Python 3.13+.

**Session event 6481:**

The dispatch overhead is about 2 µs per nested object. It comes from the generic path: cleaning the type name, resolving vector item types, checking for bare types, decoding, looking up the constructor, and then fetching `_deserialize`. Since the generator knows the concrete type at codegen time, I could precompute a per-type dict mapping constructor IDs to `_deserialize` and call it directly. Next I'll read the end of codec.py to see those helpers.

**Session event 6789:**

I'm treating the bit 31 overflow in BUG-08.5 as theoretical, since the schema has no such bit, so I'll mark it overstated. Next I'll check whether schema.tl covers everything or whether schema-core is needed. Then I'm moving BUG-08.2 to confirmed, along with help.configSimple.rules, and I'll encode AccessPointRule to check the bytes.

**Session event 5940:**

I'm checking how decode_object handles an unknown constructor when the expected type is Bool, and it looks fine: decode_bool raises on unknown IDs. I also note a minor gap: for non-primitive expected types, decode_object ignores expected_type and decodes any constructor, so a server could send the wrong type and it would be accepted.

### audit-transport

**Session event 1996:**

The file runs to 1661 lines, not the 1492 I'd assumed, and the line numbers I've been looking at line up with the view tool. Next I'm looking at `_expected_pong_ping_id(body)`, which runs on every `request()`. It decodes the whole body whenever it's bytes, so a 512 KiB `upload.saveFilePart` gets fully decoded each time, and I'm checking what `decode_message_body` does with an unknown constructor.

**Session event 3746:**

The transport -404 is a TransportError and never gets mapped to AuthKeyNotFound, which I've confirmed by reading the code. To verify it, I'd use a fake server that replies with a -404 frame to any encrypted packet, then check how many reconnects the sender attempts and what failure type the request reports. I'll also look over the tcp_abridged and tcp_intermediate transports and the fake server setup.

**Session event 4449:**

I'm checking the third point now: the spec says a message that fails the replay or time checks should be ignored, but the code raises a fatal error instead, which tears down the connection and fails every pending request. The spec also allows some service messages to be processed even when the time looks wrong, and the code's time check doesn't make that exception. I need to work out whether this is the same issue as the wall-clock jump bug or a separate one, since here a single stale or replayed message is enough to kill the connection.

**Session event 4449:**

I'm working out whether the resent messages after a long outage would be rejected as too old, and checking the order of the duplicate and time checks in the validation code to see if that happens.

**Session event 4449:**

Following up on the msg_id reset after a too-high correction: the next messages would carry lower msg_ids but higher seq_nos, which looks like code 33 to the server. That could mean every message is rejected until the IDs climb back past the old maximum. I'm not sure Telegram behaves that way, but the spec's wording on code 17 suggests lower IDs are expected there.

### audit-transport-2

**Session event 6361:**

I'm checking how the client handles a transport-level -404: the server's signal that the auth key is unknown gets flattened into a generic transport error, so the sender treats it as an ordinary connection loss and retries.

**Session event 6516:**

I'm tracing the `_receive_loop` path: a TransportFlood from `transport.recv()` is a RpcError rather than a TransportError, so it hits the generic exception handler, sets the fatal error, and fails every pending request with seconds=0 before closing the transport. On the client side, the next connect would re-raise that stored error once, and I suspect the FloodWait handling with zero seconds is what decides whether it sleeps.

**Session event 6611:**

I'm setting up a repro script with stub transports to check four scenarios: a TransportFlood should be fatal with all pending calls failing and no reconnect, an old resent child in a container should be fatal once time is trusted, and a BadServerSalt on a MsgsAck sent through send() should also be fatal, which would confirm BUG-07.1. I'm still working out the fourth case, the NewSessionCreated one.

### audit-tests-tools-ci

**Session event 3543:**

I've confirmed the tests are locking in the bug, so that's a good catch. I'm wondering whether the earlier audit's BUG-01 overlooked that the tests reinforce it, and I'll include that point. I'm also noting that the `test_native_available_returns_bool` test in test_native.py is tautological, and the xor_bytes test looks fine but gets bypassed.

### audit-tests-ci-2

**Session event 6321:**

I'm working out whether pre-release versions can pass the release checks at all. Cargo's semver form "0.2.0-rc.1" gets normalized to "0.2.0rc1" in the wheel metadata and filename, so the identity check against the raw version would fail. That suggests only plain X.Y.Z versions can go through, even if the prerelease flag is set. I still want to check whether the tests cover any rc case.

**Session event 6376:**

I'm confirming there's no prerelease version test, so I'll log Q2-05 at medium confidence because of maturin's version normalization. I also want to check that the build-wheels manifest job reads the pyproject version as-is and passes it to `manifest --version`, since the normalized wheel filename would then not match. Next I'm skimming ci_summary.py.

**Session event 6601:**

I'm noticing the PATH check in that test could fail when the venv isn't activated, which might explain the occasional failure. The bigger issue is that the free-threaded runtime test's `-I` flag makes it ignore PYTHONPATH, so it ends up exercising whatever miniproto is installed.

**Session event 6218:**

I'm noting the Dockerfile installs pnpm through an unpinned curl-pipe-sh script, so it ignores the packageManager field and pulls whatever version is latest. The Dockerfile sits in docs-site, which is outside the stated scope that only lists .dockerignore. I'm also checking whether the artifact stage's COPY of docs-site/dist/ is affected, since .dockerignore excludes docs-site/** without carving out dist.

### audit-docs

**Session event 1207:**

I'm checking the view output's line numbering, and I'll cite everything with rg -n and Get-Content instead. THOUGHTS:128 says the heap settings can't raise the fast path's per-allocation limit, and that the chunked storage was the fix. That makes DOCS-01.6, which claims the stale OOM heap cap sits below the heap settings Layer 234 needs, overstated.

**Session event 2231:**

I've spotted a likely bug: the pyproject pins winloop to ~=0.8.4, but the debug fallback only goes through 0.8.0, so it never applies to any winloop version that can actually be installed. The uvloop pin has a similar mismatch, since the fallback stops at exactly 0.23.0 while the pin allows the whole 0.23.x series. The docs also claim winloop is covered through 0.8.0, which is wrong.

**Session event 2869:**

I've found that the test-DC path is effectively dead: `real=False` is never used, and the MINIPROTO_LIVE_MODE, TEST_PHONE, TEST_CODE, and TEST_PASSWORD variables are never read. The README claim that test DC support stays documented and configurable doesn't hold, since no test-DC live test uses it. There's also a conflict to note: .env.example's MINIPROTO_TEST_CODE line contradicts the README's statement that follows.

**Session event 3262:**

The README's `client.download_media(message.media, ...)` example still works, since download accepts the raw TL object that a sent message carries, so I don't see a problem there. Next I'll look at the raw-api and session-security docs.

### Additional interrupted session observations

**Session event 3136:**

I'm seeing that at steady state, with an 8192 window, each incoming packet costs about 550 to 885 µs just for replay validation and commit, since min and nsmallest run on every packet. That's more than the whole startup RPC roundtrip, which is roughly 500 µs. This looks like a serious performance problem, likely capping throughput near 1,500 messages per second, and it's a much bigger concern than the point Gemini raised.

**Session event 3136:**

I'm going to reconsider the severity here: the per-packet cost of replay validation and commit, with min and nsmallest over the 8193-item window, is the reason this should be rated High, though I want to rerun the measurement at a quieter moment since the machine was contended. I also want to check why it's this slow, since min over 8192 ints should be closer to 100 µs than the measured figure.

**Session event 5645:**

I'm checking the replay window: the duplicate check only catches in-batch repeats, so my earlier concern about outer duplicates doesn't hold, since those get suppressed. Then I'm noting that `correct_time_offset_from_msg_id` resets `_last_msg_id` to 0, which looks like a problem.

**Session event 5645:**

I'm checking the time window in `validate_incoming`: 300 seconds into the past and 30 into the future. That matches what the spec describes, but it's applied to container children too, and server resends of older messages could fall outside it. I'm leaving that as an open question rather than a finding for now.

**Session event 5744:**

I'm noting that the spec says msg_id values should be ignored rather than treated as fatal, and that certain service messages like bad_server_salt and bad_msg_notification may still be processed even when the time is off. The code runs the time check on those too, which is the wedging issue already covered by BUG-07.6. The new finding is that every ProtocolValidationError from replay, time, or session checks is treated as fatal, which kills pending RPCs. A session_id mismatch from the server is one example.

**Session event 6095:**

The client's default 30-second request timeout bounds the hang only at the sender level, and only for direct sender users. On new_session_created the RPC times out after 30 seconds rather than being resent, and no getDifference follows. I should check whether the update manager handles connection resets some other way, such as calling getDifference on reconnect, by grepping for get_difference or getDifference.

**Session event 6183:**

I'm writing up the first finding, T2-01: the code ignores NewSessionCreated, so there's no gap signal and messages below first_msg_id never get resent. Next I'm turning to T2-02, where invalid msg_id messages are treated as fatal instead of ignored, which would fail all pending requests and then make the next caller hit a stale error.

**Session event 5927:**

The per-metric cost with a sink is about 24 µs, almost all of it in redact_mapping on three values that are already safe, and against a 500 µs RPC that comes to roughly 5% per invoke. I want to look at how redact_mapping works before deciding whether that overhead is worth cutting.

**Session event 6021:**

Only a few calls look affected: channels.checkSearchPostsFlood, channels.searchPosts, messages.getInlineBotResults, and toncenter. messages.search takes `q` instead, so its impact is narrower. getInlineBotResults is a read that should be retryable, so it now becomes non-retryable, and checkSearchPostsFlood follows the same path, though the class-based type check means a string query still resolves to False.

**Session event 6451:**

I'm checking whether a -404 mid-session could come from a malformed packet rather than a dropped auth key, since TDLib only drops the key under certain conditions. Either way, the safe path is a reconnect and resend loop, with AmbiguousRpcResult for anything not safe to retry. I'm also wondering whether TDLib's on_closed handler drops the main auth key on -404 only when the key hasn't been confirmed by the server yet.
