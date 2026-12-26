---
title: "miniproto.media.references.FileReferenceCache.refresh_media"
description: "Renew a single unambiguous reusable send, returning the identical object on a miss."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.media.references.FileReferenceCache.refresh_media"
source_path: "src/miniproto/media/references.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/references.py#L1018"
module: "miniproto.media.references"
---

## `miniproto.media.references.FileReferenceCache.refresh_media()`

```python
refresh_media(media: object, invoke: _Invoke, resolve: _Resolve) -> object
```

Renew a single unambiguous reusable send, returning the identical object on a miss.

**Parameters:**

- **media** (<code>object</code>) – Input media rejected by Telegram.
- **invoke** (<code>_Invoke</code>) – Read-only refresh request dispatcher.
- **resolve** (<code>_Resolve</code>) – Current client's peer resolver.
