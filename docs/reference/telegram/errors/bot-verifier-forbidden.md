---
title: "BOT_VERIFIER_FORBIDDEN"
description: "This bot cannot assign [verification icons](https://core.telegram.org/api/bots/verification)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:BOT_VERIFIER_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

This bot cannot assign [verification icons](https://core.telegram.org/api/bots/verification).

## Error details

- code: 403
- parameterized: no
- mapped methods: [`bots.setCustomVerification()`](/reference/telegram/functions/bots/set-custom-verification/)

## Python error class

```python
from miniproto.errors import BotVerifierForbidden
```

Public access: `miniproto.errors.BotVerifierForbidden`.

[Schema sources](/reference/telegram/#provenance)
