---
title: "FLOOD_PREMIUM_WAIT_%d"
description: "Please wait %d seconds before repeating the action, or purchase a [Telegram Premium subscription](https://core.telegram.org/api/premium) to remove this rate limit."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "420:FLOOD_PREMIUM_WAIT_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Please wait %d seconds before repeating the action, or purchase a [Telegram Premium subscription](https://core.telegram.org/api/premium) to remove this rate limit.

## Error details

- code: 420
- parameterized: yes
- mapped methods: [`upload.getFile()`](/reference/telegram/functions/upload/get-file/)

## Python error class

```python
from miniproto.errors import FloodPremiumWait
```

Public access: `miniproto.errors.FloodPremiumWait`.

[Schema sources](/reference/telegram/#provenance)
