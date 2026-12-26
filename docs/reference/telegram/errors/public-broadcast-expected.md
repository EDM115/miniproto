---
title: "PUBLIC_BROADCAST_EXPECTED"
description: "`channel` only accepts a channel, but a supergroup was passed."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PUBLIC_BROADCAST_EXPECTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

`channel` only accepts a channel, but a supergroup was passed.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updatePersonalChannel()`](/reference/telegram/functions/account/update-personal-channel/)

## Python error class

```python
from miniproto.errors import PublicBroadcastExpected
```

Public access: `miniproto.errors.PublicBroadcastExpected`.

[Schema sources](/reference/telegram/#provenance)
