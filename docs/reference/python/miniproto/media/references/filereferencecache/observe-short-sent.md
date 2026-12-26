---
title: "miniproto.media.references.FileReferenceCache.observe_short_sent"
description: "Recover the origin of a committed short send without keeping the original request."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.media.references.FileReferenceCache.observe_short_sent"
source_path: "src/miniproto/media/references.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/references.py#L719"
module: "miniproto.media.references"
---

## `miniproto.media.references.FileReferenceCache.observe_short_sent()`

```python
observe_short_sent(request: object, result: object, self_id: int | None = None) -> None
```

Recover the origin of a committed short send without keeping the original request.

**Parameters:**

- **request** (<code>object</code>) – Original unwrapped ordinary send, providing the missing destination and protection flags.
- **result** (<code>object</code>) – Short sent-message response accepted by the update manager.
- **self_id** (<code>int | None</code>) – Current login's user ID for Saved Messages, when available.
