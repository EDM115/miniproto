---
title: "inputStarsTransaction"
description: "Telegram type inputStarsTransaction returning InputStarsTransaction."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputStarsTransaction"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x206ae6d1"
---

## Signature

```tl
inputStarsTransaction#206ae6d1 flags:# refund:flags.0?true id:string = InputStarsTransaction;
```

## Result type

`InputStarsTransaction`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| refund | flags.0?true | flags.0 | — |  |
| id | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| refund | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputStarsTransaction
```

Public access: `miniproto.raw.types.InputStarsTransaction`.

## Result family

[`InputStarsTransaction`](/reference/telegram/types/results/input-stars-transaction/)

## Relationships

- Result family: [`InputStarsTransaction`](/reference/telegram/types/results/input-stars-transaction/)
- Accepted by: [`payments.getStarsTransactionsByID()`](/reference/telegram/functions/payments/get-stars-transactions-by-id/)

[Schema sources](/reference/telegram/#provenance)
