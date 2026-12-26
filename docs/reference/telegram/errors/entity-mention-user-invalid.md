---
title: "ENTITY_MENTION_USER_INVALID"
description: "You mentioned an invalid user."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:ENTITY_MENTION_USER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You mentioned an invalid user.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import EntityMentionUserInvalid
```

Public access: `miniproto.errors.EntityMentionUserInvalid`.

[Schema sources](/reference/telegram/#provenance)
