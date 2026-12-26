---
title: "TTL_PERIOD_INVALID"
description: "The specified TTL period is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:TTL_PERIOD_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified TTL period is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.createChannel()`](/reference/telegram/functions/channels/create-channel/), [`messages.createChat()`](/reference/telegram/functions/messages/create-chat/), [`messages.setDefaultHistoryTTL()`](/reference/telegram/functions/messages/set-default-history-ttl/), [`messages.setHistoryTTL()`](/reference/telegram/functions/messages/set-history-ttl/)

## Python error class

```python
from miniproto.errors import TtlPeriodInvalid
```

Public access: `miniproto.errors.TtlPeriodInvalid`.

[Schema sources](/reference/telegram/#provenance)
