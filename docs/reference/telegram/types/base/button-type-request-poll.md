---
title: "buttonTypeRequestPoll"
description: "Telegram type buttonTypeRequestPoll returning ButtonType."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "buttonTypeRequestPoll"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xaacfff84"
---

## Signature

```tl
buttonTypeRequestPoll#aacfff84 flags:# quiz:flags.0?Bool = ButtonType;
```

## Result type

`ButtonType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| quiz | flags.0?Bool | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| quiz | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ButtonTypeRequestPoll
```

Public access: `miniproto.raw.types.ButtonTypeRequestPoll`.

## Result family

[`ButtonType`](/reference/telegram/types/results/button-type/)

## Relationships

- Result family: [`ButtonType`](/reference/telegram/types/results/button-type/)
- Related constructors: [`buttonTypeDefault`](/reference/telegram/types/base/button-type-default/), [`buttonTypeRequestGeoLocation`](/reference/telegram/types/base/button-type-request-geo-location/), [`buttonTypeRequestPeer`](/reference/telegram/types/base/button-type-request-peer/), [`buttonTypeRequestPhone`](/reference/telegram/types/base/button-type-request-phone/), [`buttonTypeSimpleWebView`](/reference/telegram/types/base/button-type-simple-web-view/), [`inputButtonTypeRequestPeer`](/reference/telegram/types/base/input-button-type-request-peer/)
- Accepted by: [`keyboardButton`](/reference/telegram/types/base/keyboard-button/)

[Schema sources](/reference/telegram/#provenance)
