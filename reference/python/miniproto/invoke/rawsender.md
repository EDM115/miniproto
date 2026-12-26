# miniproto.invoke.RawSender

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/rawsender/

## `miniproto.invoke.RawSender`

Bases: <code>Protocol</code>

Minimal connected sender capability required by the RPC invocation layer.

Credential invalidation additionally requires `auth_key_dc_id` and `state.auth_key` provenance. Custom senders without these optional attributes are disconnected on invalid-key errors without mutating stored credentials.

## Public members

- [`request()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/rawsender/request.md) — Send one RPC body, applying sender-specific timeout and retry behavior.
- [`disconnect()`](https://edm115.github.io/miniproto/reference/python/miniproto/invoke/rawsender/disconnect.md) — Close the sender's transport and release its pending connection resources.
