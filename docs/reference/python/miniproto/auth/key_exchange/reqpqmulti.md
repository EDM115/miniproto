---
title: "miniproto.auth.key_exchange.ReqPQMulti"
description: "Serialized ``req_pq_multi`` request carrying a client nonce."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.auth.key_exchange.ReqPQMulti"
source_path: "src/miniproto/auth/key_exchange.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/key_exchange.py#L94"
aliases: ["miniproto.auth.ReqPQMulti"]
module: "miniproto.auth.key_exchange"
---

## `miniproto.auth.key_exchange.ReqPQMulti`

```python
ReqPQMulti(nonce: int) -> None
```

Serialized `req_pq_multi` request carrying a client nonce.

**Parameters:**

- **nonce** (<code>int</code>) – Random 128-bit client nonce.

## Public members

- [`serialize()`](/reference/python/miniproto/auth/key_exchange/reqpqmulti/serialize/) — Serialize the request using Telegram's MTProto constructor layout.
