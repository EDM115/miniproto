---
title: "BROADCAST_PUBLIC_VOTERS_FORBIDDEN"
description: "You can't forward polls with public voters."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BROADCAST_PUBLIC_VOTERS_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You can't forward polls with public voters.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import BroadcastPublicVotersForbidden
```

Public access: `miniproto.errors.BroadcastPublicVotersForbidden`.

[Schema sources](/reference/telegram/#provenance)
