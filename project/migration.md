# Migration

Source: https://edm115.github.io/miniproto/project/migration/

## Expect Alpha breaking changes

Before a stable release, `miniproto` may make intentional breaking changes. Pin the deployed version, read its changelog and test a migration with a copied non-production account/session before applying it to a durable deployment. Do not assume that a pre-1.0 helper, generated import, serialized session or default remains source-compatible indefinitely.

## Upgrade from 0.2 to 0.3

Use the same application credentials, session key and per-account path. Stop the old process and take a protected backup. Update the package as a unit. Install Rust 1.101 or newer before rebuilding from source. A stale local `_native` module can have old framing or codec behavior even when its import succeeds. In a checkout, run `uv sync --group docs` and `uv run maturin develop --release --locked`. Make a read-only identity check before enabling application writes.

### Inspect your raw requests

The supported layer rises from 234 to 238. Five existing wire IDs changed, for `userFull`, `messages.sponsoredMessages`, `inputMessageReadMetric`, `updateChannelTooLong` and `channels.joinChannel()`. Rebuild saved request bytes from their original data. Match nested fields, shared flags and boolean values exactly. To construct an isolated vector, pass the element type to `encode_vector()` or `decode_vector()`.  
Generated types now load individually. Resolve names with imports or the public module attributes. Keep type stubs alongside the matching runtime. [Provenance](https://edm115.github.io/miniproto/reference/telegram.md#provenance) distinguishes TDLib's pinned declarations from the public website.

### Check login and routing assumptions

| If your application used…                     | Change for 0.3                                                                                                                                                        |
| --------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| An auth key as proof of login                 | Check `await client.is_authorized()` and handle reauthorization. A key can be created before a user or bot signs in.                                                  |
| A phone callback for every challenge          | Use [begin_phone_login](https://edm115.github.io/miniproto/start/authentication.md#handle-the-challenge-one-step-at-a-time) for email setup, explicit registration, cancellation or delivery changes. |
| Fixed Telegram bootstrap endpoints            | Allow managed refreshes or set `auto_refresh_dc_options=False`. Explicit custom endpoint lists stay pinned by default.                                                |
| A numeric bot recipient with no cached entity | Pass `Peer(id=user_id, kind="user")` for a known private user. Preserve incoming message peers where possible.                                                        |
| A minimal profile's hash on ordinary calls    | Resolve a full or from-message reference. For profile photos, use `client.resolve_peer_photo_location()`.                                                             |
| Permanent credentials in a custom sender      | Account for a temporary key when cloud PFS is enabled or Telegram requires parallel sessions. Keep that key in memory.                                                |

### Check writes and downloads

- Omit `random_id` to generate it or provide a nonzero signed 64-bit value. Keep that value stable for the same operation. Track scheduled sends and quick replies in their own message namespaces.
- `edit_message()` distinguishes omitted text from a deliberately empty caption. Use raw history if your consumer needs service messages and placeholders. `iter_history()` counts concrete messages and advances over empty records.
- Reconcile repeated or missing actions across an upgrade. Recovery can run on intake pressure, missing peer data or prolonged silence. Check the [queue policy](https://edm115.github.io/miniproto/guides/updates.md#choose-a-queue-policy) and retain application deduplication.
- Treat protected, self-destructing or auto-deleting media as non-reusable. When a scheduled, cached or message-backed reference expires, preserve the original media identity. Finite downloads require full coverage at every concurrency setting. Limit a single low-level CDN request to 1 MiB.
- Implicit range caches now belong to one connected client and login. For [low-level downloads](https://edm115.github.io/miniproto/guides/media.md#cache-byte-ranges), replace `range_cache=True` or implicit read-ahead with a `DownloadRangeCache` instance and await `cache.clear()` when finished.
- A plain `invoke()` can renew an explicitly rejected [file reference](https://edm115.github.io/miniproto/guides/media.md#handle-an-album-rejection), including a specific album attachment. Set `refresh_file_references=False` if your error handler owns this recovery. Use tuples for generated vectors. If your client overrides `invoke()`, accept and forward the new keyword alongside `retry`.
- Measured uploads can repair a missing part. Keep the source stable through the final send. To opt out, set `retry=False`. The optional streaming path avoids spooling by giving up missing-part replay and uploaded-photo support.
- Constrain CPU with `media_crypto_workers=0` for inline work or a positive worker limit. Use a shared `MediaBudget` only for clients on the same active event loop. Keep the extra limit large enough for a rounded request.

### For low-level transport users

Automatic gzip applies to eligible typed methods of at least 256 bytes when boxing still saves 10% or more. A custom test server should unwrap `gzip_packed` before decoding an API call. The enclosed method remains content-related. For captures requiring an uncompressed body, pass `TransportConfig(compress_requests=False)`.  
Use the sender's `send()` for one-way ACKs, copies, containers and ordinary resend requests. Keep API calls content-related. Reserve `http_wait` for HTTP transports. Selecting `tcp_full` requires ordinary TCP and omitting quick ACKs. Construct a fresh frame codec on every new connection.  
Unsolicited sender waits stop on disconnect. Update iterators remain open-ended. A cancelled request can cause a best-effort answer drop. `acked(msg_id)` can now reflect a correlated response as well as an explicit acknowledgement. Code inspecting `PendingRequest` must handle a single optional `quick_ack_waiter` and a lazily allocated `initialization_ids` collection.

## Durable session storage is now the default

`Client(ClientConfig(...))` uses encrypted SQLite at `miniproto.session.sqlite` when `session_storage` is omitted. It requires a constructor key or `MINIPROTO_SESSION_KEY`; callers that previously expected an ephemeral default must explicitly pass `InMemorySessionStorage()` for tests or throwaway use. `session_storage` takes precedence over `session_path`.

Use a distinct session path for each account/deployment. Do not point multiple unrelated accounts at the same default relative file. See [Session Security](https://edm115.github.io/miniproto/guides/session-security.md) for authenticated storage, key material and operational handling.

## Custom storage and portable sessions

Custom `SessionStorage` implementations must provide atomic synchronous mutations via `mutate()` and revision snapshots via `domain_revisions()`. An unlocked `load()` followed by `save()` can lose concurrent authorization, peer, update, salt or media-DC changes and is not conformant.

Portable string import is deliberately guarded: it requires a disconnected client and refuses to replace nonempty storage unless `replace=True` is explicit. Telethon and Pyrogram formats preserve less state than a full miniproto record; configure original API credentials and allow the documented one-time update-state bootstrap. Treat every imported string and passphrase as a bearer secret.

## Update duplicate-key migration

After the channel-aware and zero-count duplicate-key change, one previously recovered PTS-less channel event may be delivered again after upgrading because older state may have recorded it under the former key. Positive-count PTS/QTS cursor checks still apply, so make durable application side effects idempotent.

## RPC decoding and inbound framing

`GzipPacked.unpack()` defaults to a 16 MiB total decompressed-output limit. `decode_rpc_response()` and `decode_result_payload()` default to 16 MiB per gzip wrapper and cap nesting at 16 wrappers. `Client` passes `ClientConfig.transport.max_payload_size` to RPC result decoding and pushed-update dispatch, so that setting controls those client paths. Malformed inbound framing is fatal and fails pending RPCs, while recoverable connection and I/O failures continue through bounded reconnection and the configured request retry policy.

## Media input and cancellation

Uploads combine short reads to fill their measured parts and raise `MediaUploadError` if a reader reaches EOF before the measured size. Keep seekable sources unchanged during transfer, caller-owned readers remain open. Download failure and cancellation now wait for owned work to settle before attempting rollback and auxiliary cleanup, so cancellation can take longer when a writer or finalizer is still running. Path downloads stage replacement contents and publish them on success. Failed resumed downloads restore the original tail. Multi-session workers write their assigned ranges into one staging file.

## Generated raw API changes

The raw surface follows the pinned schema. A schema update can add/remove generated classes or fields, change available imports and remove a constructor that was present in an earlier snapshot. Regenerate and review the raw diff rather than carrying handwritten patches in generated files. The [schema and layer concept](https://edm115.github.io/miniproto/reference/telegram.md#provenance) describes the source policy; the [development guide](https://edm115.github.io/miniproto/project/development.md) gives the authoritative commands.
