---
title: "businessIntro"
description: "Telegram type businessIntro returning BusinessIntro."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "businessIntro"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x5a0a066d"
---

## Signature

```tl
businessIntro#5a0a066d flags:# title:string description:string sticker:flags.0?Document = BusinessIntro;
```

## Result type

`BusinessIntro`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| sticker | flags.0?Document | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| sticker | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BusinessIntro
```

Public access: `miniproto.raw.types.BusinessIntro`.

## Result family

[`BusinessIntro`](/reference/telegram/types/results/business-intro/)

## Relationships

- Result family: [`BusinessIntro`](/reference/telegram/types/results/business-intro/)
- Accepted by: [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)
