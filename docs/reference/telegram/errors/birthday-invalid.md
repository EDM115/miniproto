---
title: "BIRTHDAY_INVALID"
description: "An invalid age was specified, must be between 0 and 150 years."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BIRTHDAY_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

An invalid age was specified, must be between 0 and 150 years.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updateBirthday()`](/reference/telegram/functions/account/update-birthday/)

## Python error class

```python
from miniproto.errors import BirthdayInvalid
```

Public access: `miniproto.errors.BirthdayInvalid`.

[Schema sources](/reference/telegram/#provenance)
