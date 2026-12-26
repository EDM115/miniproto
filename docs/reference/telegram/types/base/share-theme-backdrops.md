---
title: "shareThemeBackdrops"
description: "Telegram type shareThemeBackdrops returning ShareThemeBackdrops."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "shareThemeBackdrops"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xaaeadce0"
---

## Signature

```tl
shareThemeBackdrops#aaeadce0 hash:int backdrops:Vector<ShareThemeBackdropOption> = ShareThemeBackdrops;
```

## Result type

`ShareThemeBackdrops`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |
| backdrops | Vector<ShareThemeBackdropOption> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ShareThemeBackdrops
```

Public access: `miniproto.raw.types.ShareThemeBackdrops`.

## Result family

[`ShareThemeBackdrops`](/reference/telegram/types/results/share-theme-backdrops/)

## Relationships

- Result family: [`ShareThemeBackdrops`](/reference/telegram/types/results/share-theme-backdrops/)
- Related constructors: [`shareThemeBackdropsNotModified`](/reference/telegram/types/base/share-theme-backdrops-not-modified/)
- Returned by: [`messages.getShareThemeBackdrops()`](/reference/telegram/functions/messages/get-share-theme-backdrops/)

[Schema sources](/reference/telegram/#provenance)
