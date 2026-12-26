# miniproto.errors

Source: https://edm115.github.io/miniproto/reference/python/miniproto/errors/

## `miniproto.errors`

Public exceptions with diagnostic redaction and Telegram RPC error classification.

## Classes

- [`MiniprotoError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/miniprotoerror.md) — Base exception for client, protocol-validation, RPC and session-storage failures.
- [`ProtocolValidationError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/protocolvalidationerror.md) — An authenticated MTProto message violated the inbound protocol contract.
- [`AmbiguousRpcResult`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/ambiguousrpcresult.md) — The transport failed after an RPC may already have reached Telegram.
- [`RpcError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md) — Raw or classified Telegram RPC failure with redacted supported diagnostic fields.
- [`InvokeError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/invokeerror.md) — Base exception for raw invocation failures before Telegram returns a typed RPC error.
- [`ClientDisconnected`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/clientdisconnected.md) — Raised when invocation cannot continue because the client disconnected.
- [`RequestTimeout`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/requesttimeout.md) — Raised when the client-side request deadline expires.
- [`ResultTypeMismatch`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/resulttypemismatch.md) — Raised when an RPC result does not match the requested result contract.
- [`BadRequest`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/badrequest.md) — Classified client-side Telegram RPC error, normally status code 400.
- [`Unauthorized`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/unauthorized.md) — Classified Telegram authorization failure with status code 401.
- [`Forbidden`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/forbidden.md) — Classified Telegram permission failure with status code 403.
- [`NotFound`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/notfound.md) — Classified Telegram missing-resource failure with status code 404.
- [`RpcTimeout`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpctimeout.md) — Classified Telegram-side or transport RPC timeout, commonly code -503.
- [`InternalServerError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/internalservererror.md) — Classified server failure eligible for retry-safe request retries, normally a 5xx RPC code.
- [`FloodWait`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/floodwait.md) — Telegram pacing failure that exposes the required wait duration in seconds.
- [`AuthError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/autherror.md) — Base exception for authentication and authorization flow failures.
- [`InvalidCode`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/invalidcode.md) — Authentication flow failure for a missing, expired or invalid phone code.
- [`PasswordRequired`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/passwordrequired.md) — Authentication flow requires a configured two-factor password.
- [`PasswordInvalid`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/passwordinvalid.md) — Authentication flow received an invalid two-factor password.
- [`SignUpRequired`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/signuprequired.md) — Authentication flow requires creating a Telegram account first.
- [`AuthKeyNotFound`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/authkeynotfound.md) — Authentication key is invalid, unregistered or no longer available.
- [`AuthKeyRegenerationRequired`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/authkeyregenerationrequired.md) — Authentication key is duplicated or unsynchronized and must be replaced.
- [`InvalidDatacenter`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/invaliddatacenter.md) — The requested datacenter is unavailable or Telegram rejects it.
- [`DatacenterMigration`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/datacentermigration.md) — Telegram directs the request to `dc_id` for a named migration kind.
- [`TransportFlood`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/transportflood.md) — Raised for transport-level 429 responses, not ordinary RPC flood waits.
- [`PendingRpcLimitExceeded`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/pendingrpclimitexceeded.md) — Raised when a sender has too many in-flight RPCs and cannot accept more.
- [`SessionStorageError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/sessionstorageerror.md) — Raised when session persistence cannot safely continue.
- [`SessionEnvelopeError`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/sessionenvelopeerror.md) — Raised when an encrypted session envelope fails validation or authentication.
- [`FloodPremiumWait`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/floodpremiumwait.md) — Telegram limits media transfer speed for a non-Premium account.
- [`PhoneCodeInvalid`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/phonecodeinvalid.md) — Telegram rejected the supplied phone verification code.

## Functions

- [`classify_rpc_error()`](https://edm115.github.io/miniproto/reference/python/miniproto/errors/classify-rpc-error.md) — Return the specific Telegram error while retaining its wire code, request and context.
