---
title: "TOPIC_NOT_MODIFIED"
description: "The updated topic info is equal to the current topic info, nothing was changed."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TOPIC_NOT_MODIFIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The updated topic info is equal to the current topic info, nothing was changed.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.editForumTopic` (unavailable in this API snapshot), [`messages.editForumTopic()`](/reference/telegram/functions/messages/edit-forum-topic/)

## Python error class

```python
from miniproto.errors import TopicNotModified
```

Public access: `miniproto.errors.TopicNotModified`.

[Schema sources](/reference/telegram/#provenance)
