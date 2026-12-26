---
title: "CHANNEL_TOO_BIG"
description: "This channel has too many participants (>1000) to be deleted."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHANNEL_TOO_BIG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This channel has too many participants (>1000) to be deleted.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.deleteHistory()`](/reference/telegram/functions/channels/delete-history/)

## Python error class

```python
from miniproto.errors import ChannelTooBig
```

Public access: `miniproto.errors.ChannelTooBig`.

[Schema sources](/reference/telegram/#provenance)
