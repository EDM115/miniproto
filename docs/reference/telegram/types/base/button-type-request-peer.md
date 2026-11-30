---
title: "buttonTypeRequestPeer"
description: "Telegram type buttonTypeRequestPeer returning ButtonType."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "buttonTypeRequestPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x4f58a237"
---

## Signature

```tl
buttonTypeRequestPeer#4f58a237 flags:# button_id:int peer_type:RequestPeerType max_quantity:int = ButtonType;
```

## Result type

`ButtonType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| button_id | int | — | — |  |
| peer_type | RequestPeerType | — | — |  |
| max_quantity | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ButtonTypeRequestPeer
```

Public access: `miniproto.raw.types.ButtonTypeRequestPeer`.

## Result family

[`ButtonType`](/reference/telegram/types/results/button-type/)

## Relationships

- Result family: [`ButtonType`](/reference/telegram/types/results/button-type/)
- Related constructors: [`buttonTypeDefault`](/reference/telegram/types/base/button-type-default/), [`buttonTypeRequestGeoLocation`](/reference/telegram/types/base/button-type-request-geo-location/), [`buttonTypeRequestPhone`](/reference/telegram/types/base/button-type-request-phone/), [`buttonTypeRequestPoll`](/reference/telegram/types/base/button-type-request-poll/), [`buttonTypeSimpleWebView`](/reference/telegram/types/base/button-type-simple-web-view/), [`inputButtonTypeRequestPeer`](/reference/telegram/types/base/input-button-type-request-peer/)
- Accepted by: [`keyboardButton`](/reference/telegram/types/base/keyboard-button/)

[Schema sources](/reference/telegram/#provenance)
