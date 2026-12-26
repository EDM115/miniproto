---
title: "account.paidMessagesRevenue"
description: "Telegram type account.paidMessagesRevenue returning account.PaidMessagesRevenue."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.paidMessagesRevenue"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1e109708"
---

## Signature

```tl
account.paidMessagesRevenue#1e109708 stars_amount:long = account.PaidMessagesRevenue;
```

## Result type

`account.PaidMessagesRevenue`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| stars_amount | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountPaidMessagesRevenue
```

Public access: `miniproto.raw.types.AccountPaidMessagesRevenue`.

## Result family

[`account.PaidMessagesRevenue`](/reference/telegram/types/results/account-paid-messages-revenue/)

## Relationships

- Result family: [`account.PaidMessagesRevenue`](/reference/telegram/types/results/account-paid-messages-revenue/)
- Returned by: [`account.getPaidMessagesRevenue()`](/reference/telegram/functions/account/get-paid-messages-revenue/)

[Schema sources](/reference/telegram/#provenance)
