---
title: "CHANNEL_FORUM_MISSING"
description: "This supergroup is not a forum."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHANNEL_FORUM_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This supergroup is not a forum.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.createForumTopic` (unavailable in this API snapshot), `channels.deleteTopicHistory` (unavailable in this API snapshot), `channels.editForumTopic` (unavailable in this API snapshot), `channels.getForumTopics` (unavailable in this API snapshot), `channels.getForumTopicsByID` (unavailable in this API snapshot), `channels.updatePinnedForumTopic` (unavailable in this API snapshot), [`messages.createForumTopic()`](/reference/telegram/functions/messages/create-forum-topic/), [`messages.getForumTopics()`](/reference/telegram/functions/messages/get-forum-topics/)

## Python error class

```python
from miniproto.errors import ChannelForumMissing
```

Public access: `miniproto.errors.ChannelForumMissing`.

[Schema sources](/reference/telegram/#provenance)
