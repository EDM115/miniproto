---
title: "CHANNEL_TOO_LARGE"
description: "Channel is too large to be deleted; this error is issued when trying to delete channels with more than 1000 members (subject to change)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHANNEL_TOO_LARGE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Channel is too large to be deleted; this error is issued when trying to delete channels with more than 1000 members (subject to change).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.deleteChannel()`](/reference/telegram/functions/channels/delete-channel/)

## Python error class

```python
from miniproto.errors import ChannelTooLarge
```

Public access: `miniproto.errors.ChannelTooLarge`.

[Schema sources](/reference/telegram/#provenance)
