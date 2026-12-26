---
title: "miniproto.media.references.FileReferenceCache.observe_update"
description: "Index one raw update after the update manager has ordered and committed it."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.media.references.FileReferenceCache.observe_update"
source_path: "src/miniproto/media/references.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/references.py#L765"
module: "miniproto.media.references"
---

## `miniproto.media.references.FileReferenceCache.observe_update()`

```python
observe_update(update: Any) -> None
```

Index one raw update after the update manager has ordered and committed it.

**Parameters:**

- **update** (<code>Any</code>) – Individual Update or reconstructed raw Message, never an Updates envelope.
