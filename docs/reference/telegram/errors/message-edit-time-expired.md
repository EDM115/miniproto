---
title: "MESSAGE_EDIT_TIME_EXPIRED"
description: "You can't edit this message anymore, too much time has passed since its creation."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:MESSAGE_EDIT_TIME_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't edit this message anymore, too much time has passed since its creation.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/)

## Python error class

```python
from miniproto.errors import MessageEditTimeExpired
```

Public access: `miniproto.errors.MessageEditTimeExpired`.

[Schema sources](/reference/telegram/#provenance)
