---
title: "miniproto.errors.classify_rpc_error"
description: "Return the specific Telegram error while retaining its wire code, request and context."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.errors.classify_rpc_error"
source_path: "src/miniproto/errors.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/errors.py#L582"
module: "miniproto.errors"
---

## `miniproto.errors.classify_rpc_error()`

```python
classify_rpc_error(error: RpcError) -> RpcError
```

Return the specific Telegram error while retaining its wire code, request and context.

**Parameters:**

- **error** (<code>[RpcError](/reference/python/miniproto/errors/rpcerror/)</code>) – Raw or already classified RPC failure.
