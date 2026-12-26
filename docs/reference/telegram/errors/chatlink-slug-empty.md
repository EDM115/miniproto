---
title: "CHATLINK_SLUG_EMPTY"
description: "The specified slug is empty."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHATLINK_SLUG_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified slug is empty.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.deleteBusinessChatLink()`](/reference/telegram/functions/account/delete-business-chat-link/), [`account.editBusinessChatLink()`](/reference/telegram/functions/account/edit-business-chat-link/), [`account.resolveBusinessChatLink()`](/reference/telegram/functions/account/resolve-business-chat-link/)

## Python error class

```python
from miniproto.errors import ChatlinkSlugEmpty
```

Public access: `miniproto.errors.ChatlinkSlugEmpty`.

[Schema sources](/reference/telegram/#provenance)
