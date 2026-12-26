---
title: "EXTENDED_MEDIA_PEER_INVALID"
description: "Paid media is not allowed for the target peer."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:EXTENDED_MEDIA_PEER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Paid media is not allowed for the target peer.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/)

## Python error class

```python
from miniproto.errors import ExtendedMediaPeerInvalid
```

Public access: `miniproto.errors.ExtendedMediaPeerInvalid`.

[Schema sources](/reference/telegram/#provenance)
