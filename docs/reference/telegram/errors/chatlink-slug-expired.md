---
title: "CHATLINK_SLUG_EXPIRED"
description: "The specified [business chat link](https://core.telegram.org/api/business#business-chat-links) has expired."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHATLINK_SLUG_EXPIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified [business chat link](https://core.telegram.org/api/business#business-chat-links) has expired.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.deleteBusinessChatLink()`](/reference/telegram/functions/account/delete-business-chat-link/), [`account.resolveBusinessChatLink()`](/reference/telegram/functions/account/resolve-business-chat-link/)

## Python error class

```python
from miniproto.errors import ChatlinkSlugExpired
```

Public access: `miniproto.errors.ChatlinkSlugExpired`.

[Schema sources](/reference/telegram/#provenance)
