---
title: "stickers.suggestedShortName"
description: "Telegram type stickers.suggestedShortName returning stickers.SuggestedShortName."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stickers.suggestedShortName"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stickers"
layer: 238
schema_source: "tdlib"
constructor_id: "0x85fea03f"
---

## Signature

```tl
stickers.suggestedShortName#85fea03f short_name:string = stickers.SuggestedShortName;
```

## Result type

`stickers.SuggestedShortName`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| short_name | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import StickersSuggestedShortName
```

Public access: `miniproto.raw.types.StickersSuggestedShortName`.

## Result family

[`stickers.SuggestedShortName`](/reference/telegram/types/results/stickers-suggested-short-name/)

## Relationships

- Result family: [`stickers.SuggestedShortName`](/reference/telegram/types/results/stickers-suggested-short-name/)
- Returned by: [`stickers.suggestShortName()`](/reference/telegram/functions/stickers/suggest-short-name/)

[Schema sources](/reference/telegram/#provenance)
