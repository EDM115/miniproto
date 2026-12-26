---
title: "REACTIONS_COUNT_INVALID"
description: "The specified number of reactions is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:REACTIONS_COUNT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified number of reactions is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendPaidReaction()`](/reference/telegram/functions/messages/send-paid-reaction/)

## Python error class

```python
from miniproto.errors import ReactionsCountInvalid
```

Public access: `miniproto.errors.ReactionsCountInvalid`.

[Schema sources](/reference/telegram/#provenance)
