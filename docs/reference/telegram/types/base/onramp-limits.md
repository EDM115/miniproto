---
title: "onrampLimits"
description: "Telegram type onrampLimits returning OnrampLimits."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "onrampLimits"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7be2677e"
---

## Signature

```tl
onrampLimits#7be2677e base_currency:string base_min_amount:string base_max_amount:string crypto_min_amount:string crypto_max_amount:string payment_method:string = OnrampLimits;
```

## Result type

`OnrampLimits`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| base_currency | string | — | — |  |
| base_min_amount | string | — | — |  |
| base_max_amount | string | — | — |  |
| crypto_min_amount | string | — | — |  |
| crypto_max_amount | string | — | — |  |
| payment_method | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import OnrampLimits
```

Public access: `miniproto.raw.types.OnrampLimits`.

## Result family

[`OnrampLimits`](/reference/telegram/types/results/onramp-limits/)

## Relationships

- Result family: [`OnrampLimits`](/reference/telegram/types/results/onramp-limits/)
- Returned by: [`payments.getOnrampLimits()`](/reference/telegram/functions/payments/get-onramp-limits/)

[Schema sources](/reference/telegram/#provenance)
