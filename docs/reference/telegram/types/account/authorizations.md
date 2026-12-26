---
title: "account.authorizations"
description: "Telegram type account.authorizations returning account.Authorizations."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.authorizations"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4bff8ea0"
---

## Signature

```tl
account.authorizations#4bff8ea0 authorization_ttl_days:int authorizations:Vector<Authorization> = account.Authorizations;
```

## Result type

`account.Authorizations`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| authorization_ttl_days | int | — | — |  |
| authorizations | Vector<Authorization> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountAuthorizations
```

Public access: `miniproto.raw.types.AccountAuthorizations`.

## Result family

[`account.Authorizations`](/reference/telegram/types/results/account-authorizations/)

## Relationships

- Result family: [`account.Authorizations`](/reference/telegram/types/results/account-authorizations/)
- Returned by: [`account.getAuthorizations()`](/reference/telegram/functions/account/get-authorizations/)

[Schema sources](/reference/telegram/#provenance)
