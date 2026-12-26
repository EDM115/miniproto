---
title: "miniproto.media.references.FileReferenceCache.observe_chats"
description: "Apply group and channel restrictions before indexing associated messages."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.media.references.FileReferenceCache.observe_chats"
source_path: "src/miniproto/media/references.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/references.py#L314"
module: "miniproto.media.references"
---

## `miniproto.media.references.FileReferenceCache.observe_chats()`

```python
observe_chats(chats: Iterable[object]) -> None
```

Apply group and channel restrictions before indexing associated messages.

**Parameters:**

- **chats** (<code>Iterable[object]</code>) – Chat constructors accompanying the committed messages.
