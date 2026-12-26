# miniproto

Source: https://edm115.github.io/miniproto/reference/python/miniproto/

## `miniproto`

Public API for miniproto.

## Client and configuration

- [`event_loop`](https://edm115.github.io/miniproto/reference/python/miniproto/event_loop.md) — Explicit optimized asyncio event-loop selection.
- [`Client`](https://edm115.github.io/miniproto/reference/python/miniproto/client/client.md) — Async MTProto client for authorization, raw RPCs, messages, updates and media.
- [`ClientConfig`](https://edm115.github.io/miniproto/reference/python/miniproto/config/clientconfig.md) — Immutable client configuration for authentication, session storage, RPCs, updates and media.
- [`DeviceInfo`](https://edm115.github.io/miniproto/reference/python/miniproto/config/deviceinfo.md) — Application and device identity sent when initializing a Telegram session.
- [`TransportConfig`](https://edm115.github.io/miniproto/reference/python/miniproto/config/transportconfig.md) — Connection transport settings with validated timeouts and payload limits.
- [`UpdateQueueOverflowPolicy`](https://edm115.github.io/miniproto/reference/python/miniproto/config/updatequeueoverflowpolicy.md) — Public attribute `miniproto.config.UpdateQueueOverflowPolicy`.

## Messages, peers and updates

- [`Media`](https://edm115.github.io/miniproto/reference/python/miniproto/types/media.md) — Normalized Telegram media descriptor used for upload and download helpers.
- [`Message`](https://edm115.github.io/miniproto/reference/python/miniproto/types/message.md) — Normalized Telegram message returned by high-level messaging helpers.
- [`NewMessage`](https://edm115.github.io/miniproto/reference/python/miniproto/types/newmessage.md) — Update emitted for a newly received message.
- [`Peer`](https://edm115.github.io/miniproto/reference/python/miniproto/types/peer.md) — Telegram peer reference suitable for high-level client operations.
- [`Update`](https://edm115.github.io/miniproto/reference/python/miniproto/types/update.md) — Base normalized update with a UTC creation timestamp and optional raw payload.
- [`User`](https://edm115.github.io/miniproto/reference/python/miniproto/types/user.md) — Normalized Telegram user returned by peer and authorization helpers.

## Authentication

- [`AuthKeyExchange`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/authkeyexchange.md) — Perform Telegram's RSA- and DH-protected MTProto authorization handshake.
- [`AuthKeyExchangeResult`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/authkeyexchangeresult.md) — Authenticated MTProto key material and metadata produced by an exchange.
- [`AuthService`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/service/authservice.md) — Run sign-in and data-center authorization flows for one client session.
- [`LoginStage`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/login/loginstage.md) — Public type alias `miniproto.auth.login.LoginStage`.
- [`PhoneLogin`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/login/phonelogin.md) — An interactive authorization started by `Client.begin_phone_login`.

## Sessions and storage

- [`AuthKey`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/authkey.md) — Validated non-empty MTProto authorization key bound to a positive DC.
- [`DCOption`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/dcoption.md) — One validated Telegram data-centre endpoint and optional transport secret.
- [`PeerCacheEntry`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/peercacheentry.md) — Durable peer lookup metadata with a shallow-copied optional raw-field mapping.
- [`SessionRecord`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/sessionrecord.md) — Complete versioned session state with frozen, shallow collection snapshots.
- [`UpdateState`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/updatestate.md) — Non-negative Telegram update cursors and their associated server timestamp.
- [`UserIdentity`](https://edm115.github.io/miniproto/reference/python/miniproto/session/models/useridentity.md) — Durable Telegram user identity with optional private contact metadata.
- [`EncryptedSQLiteSessionStorage`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/encryptedsqlitesessionstorage.md) — Thread-safe SQLite persistence with per-domain authenticated encryption.
- [`InMemorySessionStorage`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/inmemorysessionstorage.md) — Thread-safe in-process storage that snapshots all values by serialization.
- [`SessionStorage`](https://edm115.github.io/miniproto/reference/python/miniproto/session/storage/sessionstorage.md) — Async session persistence contract with atomic synchronous transforms.
- [`SessionString`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/sessionstring.md) — Session contents with a redacted `repr`.
- [`SessionStringFormat`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/sessionstringformat.md) — Public attribute `miniproto.session.strings.SessionStringFormat`.
- [`export_session_string()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/export-session-string.md) — Export a typed or decoded session record in a portable bearer format.
- [`import_session_string()`](https://edm115.github.io/miniproto/reference/python/miniproto/session/strings/import-session-string.md) — Import a native, Telethon v1 or Pyrogram string into a validated record.

## Files and transfers

- [`DecodedFileId`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/decodedfileid.md) — Decoded local file-id fields used to recreate a media location or input media.
- [`FILE_ID_PREFIX`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/file-id-prefix.md) — Public attribute `miniproto.file_id.FILE_ID_PREFIX`.
- [`decode_file_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/decode-file-id.md) — Decode an `mpf1_` file ID without contacting Telegram.
- [`encode_file_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/encode-file-id.md) — Encode supported Telegram media or input locations into a local file ID.
- [`input_media_from_file_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/input-media-from-file-id.md) — Decode a file ID into Telegram input media.
- [`is_file_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/is-file-id.md) — Return whether a value has the miniproto file-id prefix.
- [`media_from_file_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/media-from-file-id.md) — Decode a local file ID into a reusable `Media` value.
- [`try_encode_file_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/file_id/try-encode-file-id.md) — Best-effort variant of :func:`encode_file_id`.
- [`CdnIntegrityError`](https://edm115.github.io/miniproto/reference/python/miniproto/media/cdn/cdnintegrityerror.md) — Raised when a CDN range lacks valid `FileHash` coverage or verification fails.
- [`MediaBudget`](https://edm115.github.io/miniproto/reference/python/miniproto/media/scheduler/mediabudget.md) — Share a ceiling on in-flight media request bytes across clients on one event loop.
- [`MediaDownloadResult`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediadownloadresult.md) — Completed materialized-download metadata and optional in-memory payload.
- [`MediaIntegrityError`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/mediaintegrityerror.md) — Raised when declared file hashes or download-range invariants are violated.
- [`MediaUploadResult`](https://edm115.github.io/miniproto/reference/python/miniproto/media/upload/mediauploadresult.md) — Upload metadata and the MTProto input-file reference to reuse.
- [`iter_download()`](https://edm115.github.io/miniproto/reference/python/miniproto/media/download/iter-download.md) — Stream a media range in order through a bounded window of part requests.
- [`AsyncFileReferenceRefresher`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/asyncfilereferencerefresher.md) — Public type alias `miniproto.media.references.AsyncFileReferenceRefresher`.
- [`FileReferenceSource`](https://edm115.github.io/miniproto/reference/python/miniproto/media/references/filereferencesource.md) — Public type alias `miniproto.media.references.FileReferenceSource`.

## Transport

- [`QuickAckReceipt`](https://edm115.github.io/miniproto/reference/python/miniproto/connection/sender/quickackreceipt.md) — Early transport-acknowledgement metadata for one encrypted send attempt.

## Metrics and logging

- [`InMemoryMetrics`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/inmemorymetrics.md) — Simple in-memory `MetricsSink` useful for tests and local diagnostics.
- [`LogFormat`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/logformat.md) — Public attribute `miniproto.observability.LogFormat`.
- [`MemoryDelta`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/memorydelta.md) — Start, end and peak resource snapshots for one monitored interval.
- [`MemoryMonitor`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/memorymonitor.md) — Collect resource snapshots and optionally manage a temporary tracemalloc session.
- [`MetricEvent`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/metricevent.md) — Immutable metric event recorded with a unit, attributes and wall-clock timestamp.
- [`MetricsSink`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/metricssink.md) — Protocol implemented by destinations that accept metric events.
- [`ResourceSnapshot`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/resourcesnapshot.md) — Point-in-time process and tracemalloc memory counters.
- [`StructuredFormatter`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/structuredformatter.md) — Formatter that redacts structured events and optionally emits compact JSON.
- [`configure_logging()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/configure-logging.md) — Install one redacting handler on the miniproto root logger.
- [`current_process_id()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/current-process-id.md) — Return the current operating-system process identifier.
- [`emit_event()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/emit-event.md) — Emit one structured miniproto event if the level is enabled.
- [`get_logger()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/get-logger.md) — Return the root miniproto logger or a named child logger.
- [`get_metrics_sink()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/get-metrics-sink.md) — Return the currently configured process-global metrics sink, if any.
- [`process_rss_bytes()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/process-rss-bytes.md) — Return current Windows working set or process lifetime peak Unix RSS in bytes.
- [`record_metric()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/record-metric.md) — Redact attributes and record a metric synchronously, suppressing sink failures.
- [`resource_snapshot()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/resource-snapshot.md) — Capture the reported RSS counter, active tracemalloc counters and GC object count.
- [`set_metrics_sink()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/set-metrics-sink.md) — Set the process-global metrics destination or disable metric recording.
- [`to_jsonable()`](https://edm115.github.io/miniproto/reference/python/miniproto/observability/to-jsonable.md) — Recursively convert supported observability values into JSON-compatible shapes.

## Errors

- [`AmbiguousRpcResult`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/ambiguousrpcresult.md) — The transport failed after an RPC may already have reached Telegram.
- [`AuthError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/autherror.md) — Base exception for authentication and authorization flow failures.
- [`AuthKeyNotFound`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/authkeynotfound.md) — Authentication key is invalid, unregistered or no longer available.
- [`AuthKeyRegenerationRequired`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/authkeyregenerationrequired.md) — Authentication key is duplicated or unsynchronized and must be replaced.
- [`BadRequest`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/badrequest.md) — Classified client-side Telegram RPC error, normally status code 400.
- [`ClientDisconnected`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/clientdisconnected.md) — Raised when invocation cannot continue because the client disconnected.
- [`DatacenterMigration`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/datacentermigration.md) — Telegram directs the request to `dc_id` for a named migration kind.
- [`FloodWait`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/floodwait.md) — Telegram pacing failure that exposes the required wait duration in seconds.
- [`Forbidden`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/forbidden.md) — Classified Telegram permission failure with status code 403.
- [`InternalServerError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/internalservererror.md) — Classified server failure eligible for retry-safe request retries, normally a 5xx RPC code.
- [`InvalidCode`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/invalidcode.md) — Authentication flow failure for a missing, expired or invalid phone code.
- [`InvalidDatacenter`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/invaliddatacenter.md) — The requested datacenter is unavailable or Telegram rejects it.
- [`InvokeError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/invokeerror.md) — Base exception for raw invocation failures before Telegram returns a typed RPC error.
- [`NotFound`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/notfound.md) — Classified Telegram missing-resource failure with status code 404.
- [`PasswordInvalid`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/passwordinvalid.md) — Authentication flow received an invalid two-factor password.
- [`PasswordRequired`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/passwordrequired.md) — Authentication flow requires a configured two-factor password.
- [`PendingRpcLimitExceeded`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/pendingrpclimitexceeded.md) — Raised when a sender has too many in-flight RPCs and cannot accept more.
- [`RequestTimeout`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/requesttimeout.md) — Raised when the client-side request deadline expires.
- [`ResultTypeMismatch`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/resulttypemismatch.md) — Raised when an RPC result does not match the requested result contract.
- [`RpcError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md) — Raw or classified Telegram RPC failure with redacted supported diagnostic fields.
- [`RpcTimeout`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpctimeout.md) — Classified Telegram-side or transport RPC timeout, commonly code -503.
- [`SessionEnvelopeError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/sessionenvelopeerror.md) — Raised when an encrypted session envelope fails validation or authentication.
- [`SessionStorageError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/sessionstorageerror.md) — Raised when session persistence cannot safely continue.
- [`SignUpRequired`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/signuprequired.md) — Authentication flow requires creating a Telegram account first.
- [`TransportFlood`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/transportflood.md) — Raised for transport-level 429 responses, not ordinary RPC flood waits.
- [`Unauthorized`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/unauthorized.md) — Classified Telegram authorization failure with status code 401.
