---
title: "CHAT_ABOUT_NOT_MODIFIED"
description: "About text has not changed."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_ABOUT_NOT_MODIFIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

About text has not changed.

## Error details

- code: 400
- parameterized: no
- mapped methods: `channels.editAbout` (unavailable in this API snapshot), [`messages.editChatAbout()`](/reference/telegram/functions/messages/edit-chat-about/)

## Python error class

```python
from miniproto.errors import ChatAboutNotModified
```

Public access: `miniproto.errors.ChatAboutNotModified`.

[Schema sources](/reference/telegram/#provenance)
