---
title: "TOPIC_CLOSE_SEPARATELY"
description: "The `close` flag cannot be provided together with any of the other flags."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TOPIC_CLOSE_SEPARATELY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The `close` flag cannot be provided together with any of the other flags.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.editForumTopic` (unavailable in this API snapshot), [`messages.editForumTopic()`](/reference/telegram/functions/messages/edit-forum-topic/)

## Python error class

```python
from miniproto.errors import TopicCloseSeparately
```

Public access: `miniproto.errors.TopicCloseSeparately`.

[Schema sources](/reference/telegram/#provenance)
