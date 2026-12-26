---
title: "fragment.collectibleInfo"
description: "Telegram type fragment.collectibleInfo returning fragment.CollectibleInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "fragment.collectibleInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "fragment"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6ebdff91"
---

## Signature

```tl
fragment.collectibleInfo#6ebdff91 purchase_date:int currency:string amount:long crypto_currency:string crypto_amount:long url:string = fragment.CollectibleInfo;
```

## Result type

`fragment.CollectibleInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| purchase_date | int | — | — |  |
| currency | string | — | — |  |
| amount | long | — | — |  |
| crypto_currency | string | — | — |  |
| crypto_amount | long | — | — |  |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import FragmentCollectibleInfo
```

Public access: `miniproto.raw.types.FragmentCollectibleInfo`.

## Result family

[`fragment.CollectibleInfo`](/reference/telegram/types/results/fragment-collectible-info/)

## Relationships

- Result family: [`fragment.CollectibleInfo`](/reference/telegram/types/results/fragment-collectible-info/)
- Returned by: [`fragment.getCollectibleInfo()`](/reference/telegram/functions/fragment/get-collectible-info/)

[Schema sources](/reference/telegram/#provenance)
