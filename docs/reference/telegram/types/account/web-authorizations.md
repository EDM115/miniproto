---
title: "account.webAuthorizations"
description: "Telegram type account.webAuthorizations returning account.WebAuthorizations."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.webAuthorizations"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xed56c9fc"
---

## Signature

```tl
account.webAuthorizations#ed56c9fc authorizations:Vector<WebAuthorization> users:Vector<User> = account.WebAuthorizations;
```

## Result type

`account.WebAuthorizations`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| authorizations | Vector<WebAuthorization> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountWebAuthorizations
```

Public access: `miniproto.raw.types.AccountWebAuthorizations`.

## Result family

[`account.WebAuthorizations`](/reference/telegram/types/results/account-web-authorizations/)

## Relationships

- Result family: [`account.WebAuthorizations`](/reference/telegram/types/results/account-web-authorizations/)
- Returned by: [`account.getWebAuthorizations()`](/reference/telegram/functions/account/get-web-authorizations/)

[Schema sources](/reference/telegram/#provenance)
