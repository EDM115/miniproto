---
title: "PHONE_NOT_OCCUPIED"
description: "No user is associated to the specified phone number."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_NOT_OCCUPIED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

No user is associated to the specified phone number.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`contacts.resolvePhone()`](/reference/telegram/functions/contacts/resolve-phone/)

## Python error class

```python
from miniproto.errors import PhoneNotOccupied
```

Public access: `miniproto.errors.PhoneNotOccupied`.

[Schema sources](/reference/telegram/#provenance)
