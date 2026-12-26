---
title: "inputBusinessIntro"
description: "Telegram type inputBusinessIntro returning InputBusinessIntro."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputBusinessIntro"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x09c469cd"
---

## Signature

```tl
inputBusinessIntro#09c469cd flags:# title:string description:string sticker:flags.0?InputDocument = InputBusinessIntro;
```

## Result type

`InputBusinessIntro`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| sticker | flags.0?InputDocument | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| sticker | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBusinessIntro
```

Public access: `miniproto.raw.types.InputBusinessIntro`.

## Result family

[`InputBusinessIntro`](/reference/telegram/types/results/input-business-intro/)

## Relationships

- Result family: [`InputBusinessIntro`](/reference/telegram/types/results/input-business-intro/)
- Accepted by: [`account.updateBusinessIntro()`](/reference/telegram/functions/account/update-business-intro/)

[Schema sources](/reference/telegram/#provenance)
