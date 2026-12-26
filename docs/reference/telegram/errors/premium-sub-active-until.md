---
title: "PREMIUM_SUB_ACTIVE_UNTIL_%d"
description: "You already have a premium subscription active until unixtime %d ."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "420:PREMIUM_SUB_ACTIVE_UNTIL_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You already have a premium subscription active until unixtime %d .

## Error details

- code: 420
- parameterized: yes
- mapped methods: [`payments.applyGiftCode()`](/reference/telegram/functions/payments/apply-gift-code/)

## Python error class

```python
from miniproto.errors import PremiumSubActiveUntil
```

Public access: `miniproto.errors.PremiumSubActiveUntil`.

[Schema sources](/reference/telegram/#provenance)
