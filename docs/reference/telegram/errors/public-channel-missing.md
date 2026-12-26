---
title: "PUBLIC_CHANNEL_MISSING"
description: "You can only export group call invite links for public chats or channels."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:PUBLIC_CHANNEL_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can only export group call invite links for public chats or channels.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`phone.exportGroupCallInvite()`](/reference/telegram/functions/phone/export-group-call-invite/)

## Python error class

```python
from miniproto.errors import PublicChannelMissing
```

Public access: `miniproto.errors.PublicChannelMissing`.

[Schema sources](/reference/telegram/#provenance)
