---
title: "miniproto.connection.obfuscation.mtproxy_address"
description: "Validate an explicit MTProxy URL without including its secret in diagnostics"
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.connection.obfuscation.mtproxy_address"
source_path: "src/miniproto/connection/obfuscation.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/connection/obfuscation.py#L36"
module: "miniproto.connection.obfuscation"
---

## `miniproto.connection.obfuscation.mtproxy_address()`

```python
mtproxy_address(url: str) -> tuple[ConnectionEndpoint, bytes]
```

Validate an explicit MTProxy URL without including its secret in diagnostics

**Parameters:**

- **url** (<code>str</code>) – Proxy location in `mtproxy://host:port?secret=HEX` form.
