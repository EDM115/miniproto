# miniproto.invoke

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/

## `miniproto.invoke`

Prepare, send, decode, retry and persist low-level Telegram RPC state.

## Types and constants

- [`TELEGRAM_LAYER`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/telegram-layer.md) — Public attribute `miniproto.invoke.TELEGRAM_LAYER`.
- [`INIT_CONNECTION_ENVELOPES`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/init-connection-envelopes.md) — Public attribute `miniproto.invoke.INIT_CONNECTION_ENVELOPES`.
- [`SenderFactory`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/senderfactory.md) — Public attribute `miniproto.invoke.SenderFactory`.

## Classes

- [`RawSender`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/rawsender.md) — Minimal connected sender capability required by the RPC invocation layer.
- [`MethodFloodWaitCache`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/methodfloodwaitcache.md) — Bounded client-local cache for Telegram's method-scoped flood waits.

## Functions

- [`wrap_raw_request()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/wrap-raw-request.md) — Wrap a raw request for transmission.
- [`sender_needs_init()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/sender-needs-init.md) — Return whether `sender` still needs its first init-connection envelope.
- [`mark_sender_initialized()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/mark-sender-initialized.md) — Mark a sender as initialized when it permits dynamic state attributes.
- [`decode_rpc_response()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/decode-rpc-response.md) — Decode and validate an RPC result, translating Telegram error bodies.
- [`decode_result_payload()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/decode-result-payload.md) — Decode RPC result bytes through at most 16 gzip wrappers, preserving decoded values.
- [`validate_result_type()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/validate-result-type.md) — Raise when a concrete TL response does not match the request result contract.
- [`result_type_for_request()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/result-type-for-request.md) — Return the innermost request's declared TL `RESULT_TYPE`, when available.
- [`is_retryable_request()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/is-retryable-request.md) — Determine whether retrying this request is protocol-safe.
- [`should_retry_rpc_error()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/should-retry-rpc-error.md) — Return whether a classified server-side RPC failure is transient enough to retry.
- [`should_sleep_for_flood_wait()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/should-sleep-for-flood-wait.md) — Return whether a flood wait is short enough for automatic sleeping.
- [`method_name_for_request()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/method-name-for-request.md) — Return the innermost wrapped request class's Telegram-qualified method name.
- [`load_session_record()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/load-session-record.md) — Load current structured or legacy session data into a `SessionRecord`.
- [`build_sender_from_session()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/build-sender-from-session.md) — Build a sender for the session DC or an explicitly selected media DC.
- [`clear_invalid_auth_key()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/clear-invalid-auth-key.md) — Atomically clear rejected origin credentials, preserving replacements and unrelated DCs.
- [`wrap_transport_failure()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/wrap-transport-failure.md) — Translate a transport exception to the RPC-level error exposed to callers.
