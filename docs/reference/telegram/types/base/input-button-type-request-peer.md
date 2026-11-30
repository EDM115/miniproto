---
title: "inputButtonTypeRequestPeer"
description: "Telegram type inputButtonTypeRequestPeer returning ButtonType."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputButtonTypeRequestPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x3fe268fe"
---

## Signature

```tl
inputButtonTypeRequestPeer#3fe268fe flags:# name_requested:flags.0?true username_requested:flags.1?true photo_requested:flags.2?true button_id:int peer_type:RequestPeerType max_quantity:int = ButtonType;
```

## Result type

`ButtonType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| name_requested | flags.0?true | flags.0 | — |  |
| username_requested | flags.1?true | flags.1 | — |  |
| photo_requested | flags.2?true | flags.2 | — |  |
| button_id | int | — | — |  |
| peer_type | RequestPeerType | — | — |  |
| max_quantity | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| name_requested | 0 | Controlled by `flags`; present when this bit is set. |
| username_requested | 1 | Controlled by `flags`; present when this bit is set. |
| photo_requested | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputButtonTypeRequestPeer
```

Public access: `miniproto.raw.types.InputButtonTypeRequestPeer`.

## Result family

[`ButtonType`](/reference/telegram/types/results/button-type/)

## Relationships

- Result family: [`ButtonType`](/reference/telegram/types/results/button-type/)
- Related constructors: [`buttonTypeDefault`](/reference/telegram/types/base/button-type-default/), [`buttonTypeRequestGeoLocation`](/reference/telegram/types/base/button-type-request-geo-location/), [`buttonTypeRequestPeer`](/reference/telegram/types/base/button-type-request-peer/), [`buttonTypeRequestPhone`](/reference/telegram/types/base/button-type-request-phone/), [`buttonTypeRequestPoll`](/reference/telegram/types/base/button-type-request-poll/), [`buttonTypeSimpleWebView`](/reference/telegram/types/base/button-type-simple-web-view/)
- Accepted by: [`keyboardButton`](/reference/telegram/types/base/keyboard-button/)

[Schema sources](/reference/telegram/#provenance)
