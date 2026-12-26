---
title: "CHANNEL_ID_INVALID"
description: "The specified supergroup ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHANNEL_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified supergroup ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.convertToGigagroup()`](/reference/telegram/functions/channels/convert-to-gigagroup/), [`messages.getFutureChatCreatorAfterLeave()`](/reference/telegram/functions/messages/get-future-chat-creator-after-leave/)

## Python error class

```python
from miniproto.errors import ChannelIdInvalid
```

Public access: `miniproto.errors.ChannelIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
