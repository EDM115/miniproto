---
title: "TOPIC_ID_INVALID"
description: "The specified topic ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TOPIC_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified topic ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.deleteTopicHistory` (unavailable in this API snapshot), `channels.editForumTopic` (unavailable in this API snapshot), `channels.updatePinnedForumTopic` (unavailable in this API snapshot), [`messages.getDiscussionMessage()`](/reference/telegram/functions/messages/get-discussion-message/), [`messages.getReplies()`](/reference/telegram/functions/messages/get-replies/)

## Python error class

```python
from miniproto.errors import TopicIdInvalid
```

Public access: `miniproto.errors.TopicIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
