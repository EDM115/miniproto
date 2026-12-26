---
title: "miniproto.media.references.FileReferenceCache.refresher"
description: "Bind the download's retained source and login to a one-shot renewal callback."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.media.references.FileReferenceCache.refresher"
source_path: "src/miniproto/media/references.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/references.py#L952"
module: "miniproto.media.references"
---

## `miniproto.media.references.FileReferenceCache.refresher()`

```python
refresher(media: object, invoke: _Invoke, resolve: _Resolve) -> AsyncFileReferenceRefresher | None
```

Bind the download's retained source and login to a one-shot renewal callback.

**Parameters:**

- **media** (<code>object</code>) – Original raw or normalized media, detached location or local file ID.
- **invoke** (<code>_Invoke</code>) – Current client's ordinary read RPC path.
- **resolve** (<code>_Resolve</code>) – Current client's peer resolver.
