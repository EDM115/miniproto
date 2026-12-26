---
title: "help.promoDataEmpty"
description: "Telegram type help.promoDataEmpty returning help.PromoData."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.promoDataEmpty"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x98f6ac75"
---

## Signature

```tl
help.promoDataEmpty#98f6ac75 expires:int = help.PromoData;
```

## Result type

`help.PromoData`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| expires | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpPromoDataEmpty
```

Public access: `miniproto.raw.types.HelpPromoDataEmpty`.

## Result family

[`help.PromoData`](/reference/telegram/types/results/help-promo-data/)

## Relationships

- Result family: [`help.PromoData`](/reference/telegram/types/results/help-promo-data/)
- Related constructors: [`help.promoData`](/reference/telegram/types/help/promo-data/)
- Returned by: [`help.getPromoData()`](/reference/telegram/functions/help/get-promo-data/)

[Schema sources](/reference/telegram/#provenance)
