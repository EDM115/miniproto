---
title: "CHAT_PUBLIC_REQUIRED"
description: "You can only enable join requests in public groups."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHAT_PUBLIC_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can only enable join requests in public groups.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.toggleJoinRequest()`](/reference/telegram/functions/channels/toggle-join-request/)

## Python error class

```python
from miniproto.errors import ChatPublicRequired
```

Public access: `miniproto.errors.ChatPublicRequired`.

[Schema sources](/reference/telegram/#provenance)
