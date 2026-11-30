# 01 — Security, Protocol & Correctness Findings

Back to [Audit Index](./README.md).

---

## Security Findings

### [SEC-01] PowerShell command injection in `live-media-bench.yml` with 13 secrets in `env:`

- **Evidence:**
  - `.github/workflows/live-media-bench.yml:109, 117, 122-126, 139-145` — interpolates unconstrained free-text `workflow_dispatch` inputs (`inputs.dc_id`, `inputs.file_id`, `inputs.size`, `inputs.repeat`) directly inside `pwsh` double-quoted strings.
  - `.github/workflows/live-media-bench.yml:78-90` — loads 13 production Telegram credentials (`MINIPROTO_API_ID`, `MINIPROTO_API_HASH`, `MINIPROTO_SESSION_KEY`, `MINIPROTO_REAL_PHONE`, `MINIPROTO_REAL_PASSWORD`, `MINIPROTO_BOT_TOKEN`, peer IDs, session backups, string sessions, passphrase) into job `env:`.
- **Impact:** PowerShell evaluates `$(...)` subexpressions and `$env:...` variables inside double-quoted strings. Any actor able to trigger `workflow_dispatch` can execute arbitrary commands on the runner with access to all 13 secrets.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Read all inputs exclusively from the existing `$env:MINIPROTO_LIVE_BENCH_*` environment variables (never `${{ inputs.* }}` inside `run:`), and validate `dc_id` and `repeat` as positive integers before invoking commands.

### [SEC-02] SQLite v1 envelope domain-binding bypass, unauthenticated headers, and cross-DB key reuse

- **Evidence:**
  - `src/miniproto/session/storage.py:591` — `_decrypt()` checks `envelope_domain != domain` only when `version == _ENVELOPE_VERSION` (`2`), bypassing domain verification for `version == 1` envelopes even when `_load_current()` reads a `session_domains` row with an explicit `domain`.
  - `src/miniproto/session/storage.py:853-863, 905-922` — `_decode_envelope()` ignores `"kdf"` and arbitrary extra JSON keys; `_mac_input()` omits `"cipher"`, `"mac"`, and `"kdf"`.
  - `src/miniproto/session/storage.py:37, 276-299, 895-902` — `_derive_keys()` uses a hardcoded global `_KDF_SALT`; `sibling()` reuses the exact same `_encryption_key` and `_mac_key` across sibling databases with no sibling binding.
- **Live reproduction:** Placing a valid v1 envelope (`domain=None`) encrypting `{"dc_id": 5, "injected_key": "owned"}` into `session_domains['metadata']` passed MAC verification on `load()` and overwrote `dc_id` from `2` to `5` while injecting `injected_key='owned'`.
- **Impact:** Cross-row and cross-database ciphertext swapping without triggering `SessionEnvelopeError`; fixed salt enables multi-target precomputation against passphrase-derived keys.
- **Effort:** M | **Risk:** MED | **Confidence:** HIGH
- **Fix sketch:** Reject `version == 1` whenever `domain is not None` in `_decrypt()`; derive per-sibling domain-separated subkeys; introduce a v3 envelope with a random per-database salt and canonical authenticated headers (or migrate to the crate's native AES-256-GCM AEAD while retaining v2 read compatibility).

### [SEC-03] Secret-redaction bypasses, AES-256-GCM fallback downgrade, and proxy header injection

- **Evidence:**
  - `src/miniproto/security/redaction.py:21-52, 130-156` — `_SENSITIVE_TEXT_RE` fails on quoted JSON/dict keys (`{"api_hash": "..."}`); `_SENSITIVE_KEY_TOKENS` omits `passphrase`, `session_string`, `new_nonce`, `api_key`, and `private_key`; `redact_text` ignores `scheme://user:pass@host` proxy URLs and `mp1:` bearer tokens; `_redact_nested` ignores `set`/`frozenset` and has no cycle guard (`RecursionError` on cyclic structures).
  - `src/miniproto/errors.py:29-41` — `ProtocolValidationError.__init__()` and `__str__()` leave `self.reason` unredacted while `__repr__()` redacts it.
  - `src/miniproto/_native_fallback.py:341-372` — `aes_256_gcm_encrypt` and `aes_256_gcm_decrypt` delegate straight to `cryptography` `AESGCM(key)` without validating 32-byte keys or 12-byte nonces (unlike `rust/miniproto/src/crypto.rs:703-741`).
  - `src/miniproto/connection/transport.py:56-59, 242-251` — `ConnectionEndpoint.__post_init__` allows `\r`, `\n`, whitespace, and control characters in `host`, which `_handshake_http_connect` interpolates into raw HTTP `CONNECT` / `Host` lines.
  - `docs-site/Dockerfile:7` and `docs-site/nginx.conf:11-13` — pipes unverified `https://get.pnpm.io/install.sh` directly into `sh`; `nginx.conf` omits `Content-Security-Policy` and `Permissions-Policy`.
- **Live reproductions:**
  - `redact_text('{"api_hash": "deadbeef1234567890"}')` returned `'{"api_hash": "deadbeef1234567890"}'` unchanged.
  - `redact_text("socks5://alice:supersecret@proxy.example:1080")` returned the credentials verbatim.
  - `redact_mapping({"passphrase": "...", "session_string": "mp1:..."})` returned both secrets unredacted.
  - `str(ProtocolValidationError("api_hash=deadbeef1234567890"))` returned `'inbound MTProto validation failed: api_hash=deadbeef1234567890'`.
  - `_native_fallback.aes_256_gcm_encrypt(b"hello", b"k"*16, b"n"*8, b"aad")` succeeded (AES-128 + 64-bit nonce), while `_native.aes_256_gcm_encrypt(...)` raised `ValueError: AES-256 key must be 32 bytes`.
- **Impact:** Credentials leak into logs/tracebacks; fallback AES-GCM silently downgrades cipher strength and creates ciphertexts unreadable by Rust; malformed hosts enable HTTP CONNECT header injection.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Update `_SENSITIVE_TEXT_RE` for optional key quotes, proxy URLs, and `mp1:` tokens; add missing key tokens, `set`/`frozenset` recursion, and an `id()` cycle guard; redact `ProtocolValidationError.__init__`/`__str__`; validate 32-byte key + 12-byte nonce in `_native_fallback.py`; reject whitespace/control characters in `ConnectionEndpoint.host`; replace `wget | sh` with `corepack`/pinned npm install and add CSP/Permissions-Policy headers in `nginx.conf`.

### [SEC-04] Low DH Miller-Rabin rounds, event-loop crypto stalls, and late `auth_key_id` verification

- **Evidence:**
  - `src/miniproto/auth/dh_validation.py:18, 35-54, 118-137` — `_MILLER_RABIN_ROUNDS = 15` ($4^{-15} = 2^{-30}$ worst-case soundness vs NIST 40–64 rounds); runs up to 30 pure-Python 2048-bit `pow()` rounds synchronously on the event loop; caches failure strings in its 32-entry LRU (evicting valid primes under untrusted inputs).
  - `src/miniproto/auth/service.py:257` and `src/miniproto/auth/password.py:72` — `compute_check_password()` runs 100,000-round `PBKDF2-HMAC-SHA512` synchronously on the asyncio event loop.
  - `rust/miniproto/src/mtproto.rs:195-215` and `src/miniproto/_native_fallback.py:182-195` — `mtproto_decode_message_raw` runs full KDF + AES-256-IGE decryption + 3x SHA-256 over arbitrarily large packets *before* checking the cleartext 8-byte `auth_key_id` or minimum 48-byte ciphertext length.
- **Impact:** Untrusted DH candidates can stall the event loop and poison the prime cache; 2FA login stalls all concurrent tasks; wrong-key/spoofed packets waste full decryption CPU before failing an O(1) prefix check.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Raise `_MILLER_RABIN_ROUNDS` to >= 40, cache only validated primes, offload DH validation and `compute_check_password()` to `asyncio.to_thread()`, and validate `packet.len() >= 72` and constant-time `auth_key_id` equality *before* AES-IGE decryption.

---

## Protocol & Correctness Bugs

### [BUG-01] `quick_ack_token` hashes ciphertext instead of MTProto 2.0 padded plaintext

- **Evidence:**
  - `rust/miniproto/src/transport.rs:58-78`, `src/miniproto/_native_fallback.py:72-83`, `src/miniproto/mtproto/quick_ack.py:13-25` — computes `SHA256(auth_key[88..120] || encrypted_packet[24..])[0..4] | 0x8000_0000`, hashing AES-IGE **ciphertext**.
  - Official Telegram spec (`https://core.telegram.org/mtproto/mtproto-transports#quick-ack`): quick-ACK token is `msg_key_large[0..4] | 0x8000_0000`, explicitly *"the same hash generated when computing the message key, except that instead of taking the middle 128 bits, the first 32 bits are taken instead"* (`SHA256(auth_key[88..120] || plaintext_with_padding)`).
  - `tools/bench/fake_mtproto.py:130` and unit tests reuse the same wrong ciphertext formula, hiding the bug offline.
- **Live reproduction:** For an encrypted packet whose `msg_key` matches MTProto 2.0, `spec_quick_ack = 0xd723aa51` while `_native.quick_ack_token = 0x8a469512` (`MATCH=False`).
- **Impact:** Quick-ACK callbacks will never match live Telegram servers; every server quick-ACK receipt is silently dropped as unknown.
- **Effort:** M | **Risk:** MED | **Confidence:** HIGH
- **Fix sketch:** Derive the quick-ACK token directly from `msg_key_large[0..4] | 0x8000_0000` during `mtproto_encode_message` (where `plaintext_with_padding` is already hashed), propagate it to `MTProtoSender._quick_acks`, and update `fake_mtproto.py` and tests to use independent spec vectors.

### [BUG-02] `UpdateManager` drops unseen channel messages forever and has fatal drainer/state bugs

- **Evidence:**
  - `src/miniproto/updates/manager.py:666-671, 442-511, 391-403` — `_channel_pts_gaps` treats any first-seen channel (`expected_pts == 0`) with `pts > pts_count` as a gap; `_recover_channel_gap` either sends invalid `updates.getChannelDifference(..., pts=0)` or returns `None` when the channel's `access_hash` is absent from `_cursor.entities` (loaded only once at `start()`, missing `PeerCache` entries), hitting `if not recovered_all: continue` without advancing `channel_pts` from `0`.
  - `src/miniproto/updates/manager.py:609-630, 139-151` — same `expected_pts == 0` logic on fresh global sessions because `start()` never calls `sync_state()`.
  - `src/miniproto/updates/manager.py:325-329, 232-240` — `_drain_raw_updates` has no exception handling; any transient RPC failure, `_MAX_DIFFERENCE_ROUNDS = 10` overflow (`RuntimeError`), or handler error kills update delivery permanently.
  - `src/miniproto/updates/manager.py:254-261, 420-440, 472-473` — mutates `_cursor`/`_duplicates` before `_persist_cursor()` (diverging on failure), and awaits `asyncio.sleep(0.5)` while holding `_state_lock` without rechecking whether the gap was filled.
  - `src/miniproto/updates/manager.py:525-544, 1032-1055, 414` — `UpdatesDifferenceTooLong` leaves `seq`/`qts`/`date` stale; `_apply_difference` drops `new_encrypted_messages`; `_raw_update_key` prefixes `type(raw).__name__`, breaking deduplication between live `UpdateNewMessage`/`UpdateShortMessage` and recovered `Message`; `_apply_sequence` advances `cursor.seq` even if recovery didn't reach it.
  - `src/miniproto/updates/manager.py:948-953` vs `src/miniproto/types.py:134` — `NewMessage.message.media` assigns raw TL `raw_message.media` (`MessageMediaEmpty()` is truthy!) instead of `Media | None` and leaves `Message.entities = ()`.
- **Live reproductions:**
  - Feeding two consecutive channel messages (`pts=50`, `pts=51`) for unseen channel `777` dropped both, fired `updates.recover_channel_gap` 4 times, and left `channel_pts=0`.
  - Feeding a plain text message with `media=types.MessageMediaEmpty()` produced `NewMessage.message.media = MessageMediaEmpty()` (`truthy=True`).
- **Impact:** Real accounts silently drop all updates from newly active channels, fail with `PTS_INVALID` on fresh sessions, lose update delivery on any single transient error, and break callers inspecting `msg.media`.
- **Effort:** M | **Risk:** MED | **Confidence:** HIGH
- **Fix sketch:** Call `sync_state()` on startup when persisted `pts == 0`; initialize unseen channels (`pts == 0`) from first observed `pts` (or `channels.getFullChannel`) and look up access hashes from live `PeerCache`/storage; snapshot `_cursor`/`_duplicates` around recovery; isolate transient/handler errors in `_drain_raw_updates`; remove the lock-held `0.5 s` sleep; refresh full state on `UpdatesDifferenceTooLong`; normalize duplicate keys by `(peer_kind, peer_id, message_id)` and normalize `NewMessage.message.media` via `media_from_raw()`.

### [BUG-03] `TransportCodec` crashes with `RuntimeError: Already borrowed` on free-threaded Python

- **Evidence:**
  - `rust/miniproto/src/lib.rs:28` — declares `#[pymodule(gil_used = false)]`.
  - `rust/miniproto/src/transport.rs:124-200` — `#[pyclass]` `TransportCodec` is non-`frozen`, taking `&self` in `encode_packet` and `&mut self` in `feed_data`/`feed_transport_data`, even though one `TransportCodec` instance is shared between send and receive paths (`src/miniproto/connection/transport.py:72, 108-120`).
- **Live reproduction (CPython `3.15.2t`, `sys._is_gil_enabled() == False`):** Concurrent `encode_packet` and `feed_transport_data` immediately failed with `RuntimeError: Already borrowed`.
- **Impact:** Crashes free-threaded Python `3.14t`/`3.15t` users whenever concurrent send and receive overlap on a connection.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Mark `TransportCodec` `#[pyclass(frozen, module = "miniproto._native")]`, keep `(mode, max_payload_size, server_side)` immutable so `encode_packet(&self)` is lock-free, and wrap `(buffer, offset)` in a `std::sync::Mutex`.

### [BUG-04] Destructive financial and side-effecting RPCs classified as `retry_safe=True`

- **Evidence:** `src/miniproto/invoke.py:59-88, 312-324` — `_SAFE_RETRY_PREFIXES` contains `"payments.can"`, `"payments.get"`, `"account.get"`, and `"messages.get"`, excluding only `messages.getbotcallbackanswer`.
- **Live reproduction:** Scanning all Layer 234 functions against `_is_retryable_request_type` returned `retry_safe=True` for `payments.cancelStarGiftOnchainOffer`, `payments.cancelStarGiftOnchainSale`, `payments.getStarGiftWithdrawalUrl`, `payments.getStarsRevenueWithdrawalUrl`, `account.getTmpPassword`, `messages.getBotWidgetQueryAnswer`, and `messages.getMessagesViews` (mutates view counts when `increment=True`).
- **Impact:** Transport drops or timeouts automatically replay destructive financial cancellations and credential/side-effecting calls.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Replace `"payments.can"` with `"payments.canpurchasestore"` and explicitly exclude withdrawal URLs, `account.gettmppassword`, `messages.getbotwidgetqueryanswer`, and `messages.getmessagesviews` with `increment=True`.

### [BUG-05] SQLite handle leak, broken legacy delete, un-clearable corrupt DB, and post-commit `KeyError`

- **Evidence:**
  - `src/miniproto/session/storage.py:383-385` — `_load_sync()` uses `with self._connect() as connection:`, which only commits/rolls back in Python `sqlite3` and **never closes** the connection.
  - `src/miniproto/session/storage.py:419-421, 451-453` — `writes = set(new_domains) if legacy_present else changed` omits deleted domains whenever `legacy_present=True`.
  - `src/miniproto/session/storage.py:450, 533` — `save()` and `clear()` call `_load_current()` (decrypting all rows) before replacing or deleting them.
  - `src/miniproto/session/storage.py:553-561` — `_connect()` omits `PRAGMA busy_timeout`, WAL mode, and `os.O_NOFOLLOW`.
  - `src/miniproto/session/storage.py:725-734` — `_advance_domain_revisions()` executes `revisions[domain] += 1` without a default, raising `KeyError` *after* `connection.commit()` for extension domains.
  - `src/miniproto/session/storage.py:638-643, 809-833` — `deserialize_session_data()` raises raw `AttributeError`/`ValueError` instead of `SessionEnvelopeError` on non-object JSON or bad datetimes; `_encode_json_value()` allows `"__miniproto_type__"` collisions and omits `allow_nan=False`.
- **Live reproductions:**
  - `os.unlink(db)` right after `await storage.load()` raised `PermissionError: [WinError 32]` on Windows.
  - `await storage.mutate(lambda _: None)` with `legacy_present=True` left all rows intact (`load()` still returned all keys).
  - `await storage.clear()` on a DB with a corrupted `metadata` envelope raised `SessionEnvelopeError: session envelope is not valid JSON`.
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Close connections in `try ... finally` inside `_load_sync()`; compute `writes = set(new_domains) | changed if legacy_present else changed`; avoid decrypting rows in `_clear_sync()` (and tolerate `SessionEnvelopeError` in `_write_replacement()`); use `revisions.get(domain, 0) + 1`; set `PRAGMA busy_timeout = 5000` and `os.O_NOFOLLOW`; normalize decode errors to `SessionEnvelopeError` and set `allow_nan=False`.

### [BUG-06] `download_file(resume=True)` crashes and truncates caller's pre-existing file

- **Evidence:** `src/miniproto/media/download.py:1555-1563, 1028, 3005-3013` — sets `verified_existing = min(original_existing, limit)`, overwrites `destination_handle.existing_bytes = verified_existing`, then calls `_iter_download_parts` even when `remaining == 0`. `_resolve_precise_mode` raises `ValueError` when `limit % 1024 != 0`, and `_cleanup_failed_destination` truncates the file to `verified_existing` instead of `original_existing`.
- **Live reproduction:** On a `10,000`-byte existing file, `download_file(..., path, limit=500, resume=True)` raised `ValueError: download offset 500 must be a multiple of 1024 bytes` and truncated the file to `500` bytes (destroying `9,500` bytes).
- **Effort:** S | **Risk:** LOW | **Confidence:** HIGH
- **Fix sketch:** Short-circuit when `remaining == 0` before `_resolve_precise_mode`, and preserve `original_existing` on `_DestinationHandle` for failure rollback.

### [BUG-07] `MTProtoSender` and `Transport` protocol & lifecycle bugs

- **Evidence & concrete failure modes:**
  1. **Fatal kill on non-pending `BadServerSalt`/`BadMsgNotification`** (`src/miniproto/connection/sender.py:950-962, 1005-1010`): `_validate_bad_message_correlation` raises fatal `ProtocolValidationError("unknown_bad_msg_id")` when `bad_msg_id` is not in `_pending` (e.g., `MsgsAck`, piggybacked container ACKs, timed-out/cancelled RPCs), closing the transport, dropping `new_server_salt`, and failing all concurrent RPCs. Validate against `_sent_message_ids` instead.
  2. **Read watchdog defeated by keepalive & graceful `close()` hang** (`src/miniproto/connection/transport.py:622, 635-653`; `sender.py:200`): `_write_raw` resets `_last_activity` while `_keepalive_loop` pings every `read_timeout / 2` (15 s); on half-open sockets, `read_timeout` never fires, and when it does, `writer.close()` hangs waiting for FIN/TLS close instead of calling `writer.transport.abort()`.
  3. **Main-session DC corruption on `FILE_MIGRATE`/`STATS_MIGRATE` + unlocked races** (`src/miniproto/client.py:1862-1884, 2125-2180, 2772-2795`): `_invoke_via_sender` migrates the main session for *all* `DatacenterMigration` kinds (including `STATS_MIGRATE_X` and `FILE_MIGRATE_X` when `media_lanes=0`), lacks a concurrency lock (racing callers fail with `InvalidDatacenter`), and `_MediaInvokeContext.__call__` loops `while True` with no cap on repeated `FILE_MIGRATE`.
  4. **`disconnect()` races with `connect()`/`_reconnect()`** (`src/miniproto/connection/sender.py:280-332, 1396-1446`): `disconnect()` skips `_connect_lock` and neither `connect()` nor `_reconnect()` rechecks `self._closing` after `await open_transport(...)`, leaking sockets and watchdogs.
  5. **`_retry_bad_message()` failure crashes `_receive_loop`** (`src/miniproto/connection/sender.py:1171-1184, 661-666`): calls `_send_pending(..., fail_future_on_error=True)` inside `_receive_loop`; on a `retry_safe=False` send failure, `AmbiguousRpcResult` cancels the caller's future (`CancelledError`) AND kills `_receive_loop`.
  6. **Wall-clock jump permanently wedges sender** (`src/miniproto/mtproto/state.py:110-141, 201-235`; `sender.py:920-931`): `time_offset` anchors to `time.time()` and `validate_incoming` rejects packets *before* `BadMsgNotification(16/17)` can resync. Anchor to `time.monotonic()` or resync on authenticated `BadMsgNotification(16/17)`.
  7. **`seq_no` desync (codes 32/33) & broken `MsgResendReq`** (`src/miniproto/connection/sender.py:696-727, 995-1025`; `state.py:271-285`): `_content_related_count` increments before `transport.send()` succeeds; codes `32`/`33` don't rotate `session_id`; `MsgResendReq` allocates new `msg_id`/`seq_no` or answers `MsgsStateInfo` using `_seen_msg_ids` (inbound server IDs instead of outbound client IDs).
  8. **`InitConnection` skipped** (`src/miniproto/invoke.py:49-58, 154-174`; `client.py:1810`): `INIT_CONNECTION_ENVELOPES` skips `InvokeWithLayer(InitConnection(...))` when `invokeWithoutUpdates`, `invokeWithTakeout`, or `invokeWithBusinessConnection` is sent first, and unwrapped `_resend_pending()` calls after `_reconnect()` flip `connection_initialized = True`.
  9. **Missing MTProto service bodies** (`src/miniproto/mtproto/codec.py:26-41, 532-635`): `msg_detailed_info`, `msg_new_detailed_info`, `msgs_all_info`, `future_salts`, and `destroy_session_*` fall through to update decoding and are dropped, hanging delayed RPC replies that require `msg_resend_req`.
  10. **Proxy error normalization, flood-cache jitter, dispatch/salt cleanup & deprecated `set_event_loop`** (`transport.py:129-160`, `invoke.py:410, 438-445`, `client.py:521-530, 2251-2265, 2299-2315`, `event_loop.py:162, 188, 206-211`): `IncompleteReadError`/`LimitOverrunError`/`ValueError` during proxy handshakes bypass `TransportError` retries; `MethodFloodWaitCache`'s `math.ceil(deadline - clock())` burns a retry and sleeps 1 extra second on 1 µs timer jitter; `_receive_dispatch_loop` dies silently on `feed_raw_update` errors; `_salt_dirty` clears before `storage.mutate` succeeds; `event_loop.py` calls deprecated `asyncio.set_event_loop()`, parses `"0.23.0rc1"` as `(0, 23, 1)`, and ignores `PYTHONASYNCIODEBUG=1`.
- **Effort:** M (split cleanly into per-bug fixes) | **Risk:** MED | **Confidence:** HIGH

### [BUG-08] RPC error classification, bare `vector<T>`, TL 16 MiB truncation, and parity bugs

- **Evidence & live reproductions:**
  1. **Non-trailing `%d` RPC errors missed & status-code collision** (`src/miniproto/errors.py:482-549, 591-603, 702-710`):
     - `(400, "FILE_REFERENCE_0_EXPIRED")`, `(400, "FILE_PART_3_MISSING")`, and `(400, "PREVIOUS_CHAT_IMPORT_ACTIVE_WAIT_10MIN")` all fall back to generic `BadRequest` (missing all 5 non-trailing `%d` templates in `raw/errors.py`).
     - `(420, "2FA_CONFIRM_WAIT_60")` classifies as `TwoFaConfirmWait(RpcError)` with `seconds=None` (omitted from `_PACING_WAIT_TEMPLATES`).
     - `(500, "MSG_WAIT_FAILED")` classifies as `MsgWaitFailed(BadRequest)` instead of `InternalServerError` because `_ERROR_CLASS_BY_TEMPLATE` keys only by template name (not `(template, code)`).
  2. **Bare `vector<T>` serialized as boxed `Vector<T>`** (`tools/schema/parser.py:21`, `src/miniproto/tl/codec.py:16, 311, 330`): `AccessPointRule.ips` emits `0x1cb5c415` before the count, breaking `help.configSimple` wire compatibility.
  3. **TL bytes >= 16 MiB silent truncation & `0xFF` acceptance** (`rust/miniproto/src/tl.rs:629-662`, `src/miniproto/_native_fallback.py:553-582`): encoding `16,777,216` bytes writes header `fe000000` and decodes back as `0` bytes; `0xFF`-prefixed data decodes as 255 bytes instead of raising `ValueError`.
  4. **`decode_object(..., expected_type="Vector<int>")`** (`src/miniproto/tl/codec.py:397-417`): returns empty `Vector()` consuming 4 of 20 bytes.
  5. **Parity & edge cases**: `codec.py:_serialize_fields:478` overflows signed `encode_int` on bit-31 flags; `_native_fallback.py:140-179` (`mtproto_encode_message`) skips `len(body) % 4` check and masks `u64` instead of raising `OverflowError`; `tl/fast.py:55-76` (`materialize_empty_object`) leaks raw `KeyError`/`TypeError` and never checks `RESULT_TYPE`; Rust scalar/fast TL decoders raise `OverflowError` on negative offsets while vector/fallback decoders raise `ValueError`; `FUNCTION_CONSTRUCTORS` silently drops 4 `*Prefix` constructor-ID aliases by dict insertion order.
- **Effort:** S–M | **Risk:** LOW | **Confidence:** HIGH

### [BUG-09] Media, Auth, Peers, Messages, File ID, and Config bugs

- **Evidence & live reproductions:**
  1. **`PhotoSizeProgressive` skipped** (`src/miniproto/media/download.py:2405-2437`, `src/miniproto/file_id.py:454-486`): **live repro** — `_largest_photo_size((thumb_15k, progressive_120k))` returns `15000`; `_largest_photo_size((progressive_120k,))` returns `None` (also forcing `concurrency=1`).
  2. **`upload_file` file-handle close race** (`src/miniproto/media/upload.py:251-277, 405-410`): `with prepared.open_reader() as reader:` closes `handle` before the outer `except BaseException:` cancels/joins `produce_parts` (`asyncio.to_thread(reader.read, ...)`).
  3. **Unbounded CDN reupload loop & unshielded dedup tasks** (`src/miniproto/media/cdn.py:114-134`, `download.py:620-646, 2131-2156, 525-527`): `UploadCdnFileReuploadNeeded` loops `while True` forever and discards returned `FileHash`es; cancelling one waiter cancels shared `_FileReferenceRefreshDeduper` / `_PlainFileHashVerifier._validated_interval` for all coalesced parts; `UploadGetFileHashes` has no retry loop.
  4. **DC selection, IPv6 env, & auth edge cases** (`auth/dc.py:52, 113-147`, `session/strings.py:303-305`, `auth/service.py:96-99, 209, 322-335`, `auth/bootstrap.py:113-167`, `auth/password.py:25-26`, `auth/dh_validation.py:78-79`): `select_dc_option` and `_export_telethon` never exclude `tcpo_only`/`cdn` (when `require_cdn=False`) and fall back to `media_only` even when `allow_media_only=False`; `dc_options_from_env` leaves `ipv6=False` on `[ipv6]:port`; `AuthSentCodeSuccess` crashes with `AttributeError` on `AuthAuthorizationSignUpRequired`; `ensure_auth_key` races without checking `auth_key.dc_id == dc_id`; `has_password=True, current_algo=None` returns `InputCheckPasswordEmpty()`; `validate_srp_b` rejects valid `< 248`-byte big-endian `srp_B`.
  5. **Peers, messages, file IDs & config** (`peers.py:213-229, 270-281, 678-695, 854-863`, `session/peer_merge.py:62-70, 129-135`, `session/peer_aliases.py:10-20`, `messages.py:55-63, 78-107, 175-188`, `file_id.py:120-165, 279-297`, `config.py:34, 42-59, 165-202`):
     - `PeerCache._seed_dialog_peers` passes `exclude_pinned=True` (skipping pinned chats), accepts `min`-peer `access_hash=None` without re-seeding, marks `ChannelForbidden` complete (wiping cached usernames), and searches `PeerUser` with `kind=None`.
     - `peer_merge.py` drops cached `user` metadata on `self` promotion, duplicates `user` when `self` exists, and lets older timestamps overwrite newer ones; `normalize_username` fails on `?start=` / `/s/` / `/joinchat/`.
     - `message_from_send_result` returns the first arbitrary `UpdateNewMessage` in `Updates` without correlating `UpdateMessageID` (and returns `id=0` when only `UpdateMessageID` is present).
     - **Live repro:** `encode_file_id` emits `mpf1_` strings for `file_reference=b""` that fail `decode_file_id` (`ValueError: miniproto file id is missing fr`), and misclassifies `Media(location=None, raw=Photo)` as `"document"`.
     - **Live repro:** `parse_message_text("```hello", "markdown")` silently drops two backticks (`'`hello'`), and `"***bold***"` emits `'*bold*'` with bold on `'*bold'`.
     - `TransportConfig.__post_init__` never validates `mode`; float/int checks in `config.py` accept `NaN`, `inf`, and `bool`.
- **Effort:** S–M | **Risk:** LOW | **Confidence:** HIGH
