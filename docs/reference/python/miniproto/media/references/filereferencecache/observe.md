---
title: "miniproto.media.references.FileReferenceCache.observe"
description: "Index a successful plain RPC result from the current login."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.media.references.FileReferenceCache.observe"
source_path: "src/miniproto/media/references.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/references.py#L701"
module: "miniproto.media.references"
---

## `miniproto.media.references.FileReferenceCache.observe()`

```python
observe(request: object, result: object) -> None
```

Index a successful plain RPC result from the current login.

**Parameters:**

- **request** (<code>object</code>) – Unwrapped request. Business and takeout contexts are separate.
- **result** (<code>object</code>) – Decoded Telegram response.
