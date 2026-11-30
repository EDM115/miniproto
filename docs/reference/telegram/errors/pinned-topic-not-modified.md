---
title: "PINNED_TOPIC_NOT_MODIFIED"
description: "The specified topic is already pinned."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PINNED_TOPIC_NOT_MODIFIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 234
schema_source: "tdlib"
---

The specified topic is already pinned.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.updatePinnedForumTopic` (unavailable in this API snapshot)

## Python error class

```python
from miniproto.errors import PinnedTopicNotModified
```

Public access: `miniproto.errors.PinnedTopicNotModified`.

[Schema sources](/reference/telegram/#provenance)
