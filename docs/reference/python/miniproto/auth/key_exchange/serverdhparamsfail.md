---
title: "miniproto.auth.key_exchange.ServerDHParamsFail"
description: "Decoded ``server_DH_params_fail`` response reporting a rejected request."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.auth.key_exchange.ServerDHParamsFail"
source_path: "src/miniproto/auth/key_exchange.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/key_exchange.py#L268"
aliases: ["miniproto.auth.ServerDHParamsFail"]
module: "miniproto.auth.key_exchange"
---

## `miniproto.auth.key_exchange.ServerDHParamsFail`

```python
ServerDHParamsFail(nonce: int, server_nonce: int, new_nonce_hash: int) -> None
```

Decoded `server_DH_params_fail` response reporting a rejected request.

**Parameters:**

- **nonce** (<code>int</code>) – Client nonce echoed by Telegram.
- **server_nonce** (<code>int</code>) – Server nonce echoed by Telegram.
- **new_nonce_hash** (<code>int</code>) – Telegram confirmation hash for the rejected exchange.

## Public members

- [`deserialize_from()`](/reference/python/miniproto/auth/key_exchange/serverdhparamsfail/deserialize-from/) — Decode fields following an already-consumed failure constructor ID.
- [`serialize()`](/reference/python/miniproto/auth/key_exchange/serverdhparamsfail/serialize/) — Serialize the failed server-parameters wrapper.
