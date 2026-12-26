---
title: "miniproto.auth.key_exchange.PQInnerDataDC"
description: "Permanent or temporary key request encrypted into ``req_DH_params``."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.auth.key_exchange.PQInnerDataDC"
source_path: "src/miniproto/auth/key_exchange.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/key_exchange.py#L163"
aliases: ["miniproto.auth.PQInnerDataDC"]
module: "miniproto.auth.key_exchange"
---

## `miniproto.auth.key_exchange.PQInnerDataDC`

```python
PQInnerDataDC(pq: bytes, p: bytes, q: bytes, nonce: int, server_nonce: int, new_nonce: int, dc_id: int, expires_in: int | None = None) -> None
```

Permanent or temporary key request encrypted into `req_DH_params`.

The random `new_nonce` binds every exchange and must stay secret until the
authorization key is established.

**Parameters:**

- **pq** (<code>bytes</code>) – Original big-endian composite value returned by Telegram.
- **p** (<code>bytes</code>) – First factor of `pq` in minimal big-endian form.
- **q** (<code>bytes</code>) – Second factor of `pq` in minimal big-endian form.
- **nonce** (<code>int</code>) – Client nonce echoed by Telegram.
- **server_nonce** (<code>int</code>) – Server nonce returned in `resPQ`.
- **new_nonce** (<code>int</code>) – Fresh random nonce that binds this key exchange.
- **dc_id** (<code>int</code>) – Wire DC ID, with the test offset applied before negating media-only, non-CDN IDs.
- **expires_in** (<code>int | None</code>) – Temporary key lifetime in seconds, or `None` for a permanent key.

## Public members

- [`serialize()`](/reference/python/miniproto/auth/key_exchange/pqinnerdatadc/serialize/) — Serialize this inner payload with its Telegram constructor ID.
