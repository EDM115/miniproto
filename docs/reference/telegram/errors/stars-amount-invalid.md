---
title: "STARS_AMOUNT_INVALID"
description: "The specified amount in stars is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARS_AMOUNT_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified amount in stars is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.updatePaidMessagesPrice()`](/reference/telegram/functions/channels/update-paid-messages-price/)

## Python error class

```python
from miniproto.errors import StarsAmountInvalid
```

Public access: `miniproto.errors.StarsAmountInvalid`.

[Schema sources](/reference/telegram/#provenance)
