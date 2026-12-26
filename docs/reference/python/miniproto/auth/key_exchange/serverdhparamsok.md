---
title: "miniproto.auth.key_exchange.ServerDHParamsOk"
description: "Successful ``server_DH_params_ok`` wrapper for encrypted DH parameters."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.auth.key_exchange.ServerDHParamsOk"
source_path: "src/miniproto/auth/key_exchange.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/key_exchange.py#L228"
aliases: ["miniproto.auth.ServerDHParamsOk"]
module: "miniproto.auth.key_exchange"
---

## `miniproto.auth.key_exchange.ServerDHParamsOk`

```python
ServerDHParamsOk(nonce: int, server_nonce: int, encrypted_answer: bytes) -> None
```

Successful `server_DH_params_ok` wrapper for encrypted DH parameters.

**Parameters:**

- **nonce** (<code>int</code>) – Client nonce echoed by Telegram.
- **server_nonce** (<code>int</code>) – Server nonce echoed by Telegram.
- **encrypted_answer** (<code>bytes</code>) – Temporary-AES-IGE encrypted `server_DH_inner_data` bytes.

## Public members

- [`deserialize_from()`](/reference/python/miniproto/auth/key_exchange/serverdhparamsok/deserialize-from/) — Decode fields following an already-consumed success constructor ID.
- [`serialize()`](/reference/python/miniproto/auth/key_exchange/serverdhparamsok/serialize/) — Serialize the successful server-parameters wrapper.
