---
title: "SHORTCUT_INVALID"
description: "The specified shortcut is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SHORTCUT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified shortcut is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.deleteQuickReplyMessages()`](/reference/telegram/functions/messages/delete-quick-reply-messages/), [`messages.deleteQuickReplyShortcut()`](/reference/telegram/functions/messages/delete-quick-reply-shortcut/), [`messages.editQuickReplyShortcut()`](/reference/telegram/functions/messages/edit-quick-reply-shortcut/), [`messages.getQuickReplyMessages()`](/reference/telegram/functions/messages/get-quick-reply-messages/)

## Python error class

```python
from miniproto.errors import ShortcutInvalid
```

Public access: `miniproto.errors.ShortcutInvalid`.

[Schema sources](/reference/telegram/#provenance)
