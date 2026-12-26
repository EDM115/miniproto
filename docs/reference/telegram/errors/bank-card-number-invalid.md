---
title: "BANK_CARD_NUMBER_INVALID"
description: "The specified card number is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BANK_CARD_NUMBER_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified card number is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`payments.getBankCardData()`](/reference/telegram/functions/payments/get-bank-card-data/)

## Python error class

```python
from miniproto.errors import BankCardNumberInvalid
```

Public access: `miniproto.errors.BankCardNumberInvalid`.

[Schema sources](/reference/telegram/#provenance)
