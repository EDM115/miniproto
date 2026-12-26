---
title: "OFFSET_PEER_ID_INVALID"
description: "The provided offset peer is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:OFFSET_PEER_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided offset peer is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.searchPosts()`](/reference/telegram/functions/channels/search-posts/), [`messages.getDialogs()`](/reference/telegram/functions/messages/get-dialogs/)

## Python error class

```python
from miniproto.errors import OffsetPeerIdInvalid
```

Public access: `miniproto.errors.OffsetPeerIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
