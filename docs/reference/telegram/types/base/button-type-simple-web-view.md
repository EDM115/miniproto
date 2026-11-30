---
title: "buttonTypeSimpleWebView"
description: "Telegram type buttonTypeSimpleWebView returning ButtonType."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "buttonTypeSimpleWebView"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc01a597a"
---

## Signature

```tl
buttonTypeSimpleWebView#c01a597a url:string = ButtonType;
```

## Result type

`ButtonType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import ButtonTypeSimpleWebView
```

Public access: `miniproto.raw.types.ButtonTypeSimpleWebView`.

## Result family

[`ButtonType`](/reference/telegram/types/results/button-type/)

## Relationships

- Result family: [`ButtonType`](/reference/telegram/types/results/button-type/)
- Related constructors: [`buttonTypeDefault`](/reference/telegram/types/base/button-type-default/), [`buttonTypeRequestGeoLocation`](/reference/telegram/types/base/button-type-request-geo-location/), [`buttonTypeRequestPeer`](/reference/telegram/types/base/button-type-request-peer/), [`buttonTypeRequestPhone`](/reference/telegram/types/base/button-type-request-phone/), [`buttonTypeRequestPoll`](/reference/telegram/types/base/button-type-request-poll/), [`inputButtonTypeRequestPeer`](/reference/telegram/types/base/input-button-type-request-peer/)
- Accepted by: [`keyboardButton`](/reference/telegram/types/base/keyboard-button/)

[Schema sources](/reference/telegram/#provenance)
