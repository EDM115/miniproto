---
title: "CHAT_LINK_EXISTS"
description: "The chat is public, you can't hide the history to new users."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_LINK_EXISTS"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The chat is public, you can't hide the history to new users.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.togglePreHistoryHidden()`](/reference/telegram/functions/channels/toggle-pre-history-hidden/)

## Python error class

```python
from miniproto.errors import ChatLinkExists
```

Public access: `miniproto.errors.ChatLinkExists`.

[Schema sources](/reference/telegram/#provenance)
