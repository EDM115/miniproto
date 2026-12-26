---
title: "miniproto.media.references.FileReferenceCache.renew_location"
description: "Renew one rejected input without recursively retrying the lookup that owns its lock."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.media.references.FileReferenceCache.renew_location"
source_path: "src/miniproto/media/references.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/references.py#L1006"
module: "miniproto.media.references"
---

## `miniproto.media.references.FileReferenceCache.renew_location()`

```python
renew_location(location: _Location, invoke: _Invoke, resolve: _Resolve) -> _Location
```

Renew one rejected input without recursively retrying the lookup that owns its lock.

**Parameters:**

- **location** (<code>_Location</code>) – Original download location or outgoing document or photo.
- **invoke** (<code>_Invoke</code>) – Current client's read-only lookup path.
- **resolve** (<code>_Resolve</code>) – Current client's peer resolver.
