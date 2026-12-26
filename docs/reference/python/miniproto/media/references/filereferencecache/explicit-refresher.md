---
title: "miniproto.media.references.FileReferenceCache.explicit_refresher"
description: "Prepare a single explicit Telegram lookup without registering a reusable file origin."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.media.references.FileReferenceCache.explicit_refresher"
source_path: "src/miniproto/media/references.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/references.py#L891"
module: "miniproto.media.references"
---

## `miniproto.media.references.FileReferenceCache.explicit_refresher()`

```python
explicit_refresher(source: FileReferenceSource, invoke: _Invoke, resolve: _Resolve) -> AsyncFileReferenceRefresher
```

Prepare a single explicit Telegram lookup without registering a reusable file origin.

**Parameters:**

- **source** (<code>[FileReferenceSource](/reference/python/miniproto/media/references/filereferencesource/)</code>) – A raw webpage, revealed paid message, single admin event getter or single transaction getter.
- **invoke** (<code>_Invoke</code>) – Current client's Telegram read path.
- **resolve** (<code>_Resolve</code>) – Current client's peer resolver for an already revealed paid message.
