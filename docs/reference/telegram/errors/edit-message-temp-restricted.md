---
title: "EDIT_MESSAGE_TEMP_RESTRICTED"
description: "Message editing is temporarily forbidden for this user due to regulatory restrictions."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:EDIT_MESSAGE_TEMP_RESTRICTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Message editing is temporarily forbidden for this user due to regulatory restrictions.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/)

## Python error class

```python
from miniproto.errors import EditMessageTempRestricted
```

Public access: `miniproto.errors.EditMessageTempRestricted`.

[Schema sources](/reference/telegram/#provenance)
