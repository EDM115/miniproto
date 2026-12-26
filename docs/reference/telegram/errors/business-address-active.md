---
title: "BUSINESS_ADDRESS_ACTIVE"
description: "The user is currently advertising a [Business Location](https://core.telegram.org/api/business#location), the location may only be changed (or removed) using [account.updateBusinessLocation &raquo;](https://core.telegram.org/method/account.updateBusinessLocation).  ."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:BUSINESS_ADDRESS_ACTIVE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The user is currently advertising a [Business Location](https://core.telegram.org/api/business#location), the location may only be changed (or removed) using [account.updateBusinessLocation &raquo;](https://core.telegram.org/method/account.updateBusinessLocation).  .

## Error details

- code: 406
- parameterized: no
- mapped methods: [`contacts.getLocated()`](/reference/telegram/functions/contacts/get-located/)

## Python error class

```python
from miniproto.errors import BusinessAddressActive
```

Public access: `miniproto.errors.BusinessAddressActive`.

[Schema sources](/reference/telegram/#provenance)
