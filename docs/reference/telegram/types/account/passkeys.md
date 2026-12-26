---
title: "account.passkeys"
description: "Telegram type account.passkeys returning account.Passkeys."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.passkeys"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf8e0aa1c"
---

## Signature

```tl
account.passkeys#f8e0aa1c passkeys:Vector<Passkey> = account.Passkeys;
```

## Result type

`account.Passkeys`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| passkeys | Vector<Passkey> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountPasskeys
```

Public access: `miniproto.raw.types.AccountPasskeys`.

## Result family

[`account.Passkeys`](/reference/telegram/types/results/account-passkeys/)

## Relationships

- Result family: [`account.Passkeys`](/reference/telegram/types/results/account-passkeys/)
- Returned by: [`account.getPasskeys()`](/reference/telegram/functions/account/get-passkeys/)

[Schema sources](/reference/telegram/#provenance)
