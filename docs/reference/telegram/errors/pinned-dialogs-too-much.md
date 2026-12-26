---
title: "PINNED_DIALOGS_TOO_MUCH"
description: "Too many pinned dialogs."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PINNED_DIALOGS_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Too many pinned dialogs.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.getDialogs()`](/reference/telegram/functions/messages/get-dialogs/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.toggleDialogPin()`](/reference/telegram/functions/messages/toggle-dialog-pin/), [`updates.getChannelDifference()`](/reference/telegram/functions/updates/get-channel-difference/)

## Python error class

```python
from miniproto.errors import PinnedDialogsTooMuch
```

Public access: `miniproto.errors.PinnedDialogsTooMuch`.

[Schema sources](/reference/telegram/#provenance)
