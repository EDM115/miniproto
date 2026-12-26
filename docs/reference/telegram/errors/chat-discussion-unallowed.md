---
title: "CHAT_DISCUSSION_UNALLOWED"
description: "You can't enable forum topics in a discussion group linked to a channel."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_DISCUSSION_UNALLOWED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't enable forum topics in a discussion group linked to a channel.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.toggleForum()`](/reference/telegram/functions/channels/toggle-forum/)

## Python error class

```python
from miniproto.errors import ChatDiscussionUnallowed
```

Public access: `miniproto.errors.ChatDiscussionUnallowed`.

[Schema sources](/reference/telegram/#provenance)
