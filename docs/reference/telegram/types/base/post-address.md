---
title: "postAddress"
description: "Telegram type postAddress returning PostAddress."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "postAddress"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x1e8caaeb"
---

## Signature

```tl
postAddress#1e8caaeb street_line1:string street_line2:string city:string state:string country_iso2:string post_code:string = PostAddress;
```

## Result type

`PostAddress`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| street_line1 | string | — | — |  |
| street_line2 | string | — | — |  |
| city | string | — | — |  |
| state | string | — | — |  |
| country_iso2 | string | — | — |  |
| post_code | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import PostAddress
```

Public access: `miniproto.raw.types.PostAddress`.

## Result family

[`PostAddress`](/reference/telegram/types/results/post-address/)

## Relationships

- Result family: [`PostAddress`](/reference/telegram/types/results/post-address/)
- Accepted by: [`paymentRequestedInfo`](/reference/telegram/types/base/payment-requested-info/), [`updateBotShippingQuery`](/reference/telegram/types/base/update-bot-shipping-query/)

[Schema sources](/reference/telegram/#provenance)
