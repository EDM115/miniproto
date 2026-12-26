---
title: "USERNAME_SUFFIX_MISSING"
description: "The required `bot` suffix is missing from the passed username."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USERNAME_SUFFIX_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The required `bot` suffix is missing from the passed username.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.checkUsername()`](/reference/telegram/functions/bots/check-username/), [`bots.createBot()`](/reference/telegram/functions/bots/create-bot/)

## Python error class

```python
from miniproto.errors import UsernameSuffixMissing
```

Public access: `miniproto.errors.UsernameSuffixMissing`.

[Schema sources](/reference/telegram/#provenance)
