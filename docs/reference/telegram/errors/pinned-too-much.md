---
title: "PINNED_TOO_MUCH"
description: "There are too many pinned topics, unpin some first."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PINNED_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 234
schema_source: "tdlib"
---

There are too many pinned topics, unpin some first.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.updatePinnedForumTopic` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import PinnedTooMuch
```

Public access: `miniproto.errors.PinnedTooMuch`.

[Schema sources](/reference/telegram/#provenance)
