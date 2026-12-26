---
title: "BIRTHDAY_ALREADY"
description: "The target user already has a birthday set."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BIRTHDAY_ALREADY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The target user already has a birthday set.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`users.suggestBirthday()`](/reference/telegram/functions/users/suggest-birthday/)

## Python error class

```python
from miniproto.errors import BirthdayAlready
```

Public access: `miniproto.errors.BirthdayAlready`.

[Schema sources](/reference/telegram/#provenance)
