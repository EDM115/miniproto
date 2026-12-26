---
title: "BANNED_RIGHTS_INVALID"
description: "You provided some invalid flags in the banned rights."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BANNED_RIGHTS_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You provided some invalid flags in the banned rights.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.editChatDefaultBannedRights()`](/reference/telegram/functions/messages/edit-chat-default-banned-rights/)

## Python error class

```python
from miniproto.errors import BannedRightsInvalid
```

Public access: `miniproto.errors.BannedRightsInvalid`.

[Schema sources](/reference/telegram/#provenance)
