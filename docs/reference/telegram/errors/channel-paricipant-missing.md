---
title: "CHANNEL_PARICIPANT_MISSING"
description: "The current user is not in the channel."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHANNEL_PARICIPANT_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The current user is not in the channel.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.deleteHistory()`](/reference/telegram/functions/channels/delete-history/)

## Python error class

```python
from miniproto.errors import ChannelParicipantMissing
```

Public access: `miniproto.errors.ChannelParicipantMissing`.

[Schema sources](/reference/telegram/#provenance)
