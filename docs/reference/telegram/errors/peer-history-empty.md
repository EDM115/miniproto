---
title: "PEER_HISTORY_EMPTY"
description: "You can't pin an empty chat with a user."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PEER_HISTORY_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't pin an empty chat with a user.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.toggleDialogPin()`](/reference/telegram/functions/messages/toggle-dialog-pin/)

## Python error class

```python
from miniproto.errors import PeerHistoryEmpty
```

Public access: `miniproto.errors.PeerHistoryEmpty`.

[Schema sources](/reference/telegram/#provenance)
