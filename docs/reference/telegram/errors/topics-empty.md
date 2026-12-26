---
title: "TOPICS_EMPTY"
description: "You specified no topic IDs."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TOPICS_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You specified no topic IDs.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.getForumTopicsByID` (unavailable in this API snapshot), [`messages.getForumTopicsByID()`](/reference/telegram/functions/messages/get-forum-topics-by-id/)

## Python error class

```python
from miniproto.errors import TopicsEmpty
```

Public access: `miniproto.errors.TopicsEmpty`.

[Schema sources](/reference/telegram/#provenance)
