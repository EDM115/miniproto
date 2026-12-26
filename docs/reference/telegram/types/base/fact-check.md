---
title: "factCheck"
description: "Telegram type factCheck returning FactCheck."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "factCheck"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb89bfccf"
---

## Signature

```tl
factCheck#b89bfccf flags:# need_check:flags.0?true country:flags.1?string text:flags.1?TextWithEntities hash:long = FactCheck;
```

## Result type

`FactCheck`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| need_check | flags.0?true | flags.0 | — |  |
| country | flags.1?string | flags.1 | — |  |
| text | flags.1?TextWithEntities | flags.1 | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| need_check | 0 | Controlled by `flags`; present when this bit is set. |
| country | 1 | Controlled by `flags`; present when this bit is set. |
| text | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import FactCheck
```

Public access: `miniproto.raw.types.FactCheck`.

## Result family

[`FactCheck`](/reference/telegram/types/results/fact-check/)

## Relationships

- Result family: [`FactCheck`](/reference/telegram/types/results/fact-check/)
- Accepted by: [`message`](/reference/telegram/types/base/message/)
- Returned by: [`messages.getFactCheck()`](/reference/telegram/functions/messages/get-fact-check/)

[Schema sources](/reference/telegram/#provenance)
