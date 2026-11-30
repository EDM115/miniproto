---
title: "stickerKeyword"
description: "Telegram type stickerKeyword returning StickerKeyword."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "stickerKeyword"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xfcfeb29c"
---

## Signature

```tl
stickerKeyword#fcfeb29c document_id:long keyword:Vector<string> = StickerKeyword;
```

## Result type

`StickerKeyword`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| document_id | long | — | — |  |
| keyword | Vector<string> | — | — |  |

## Python binding

```python
from miniproto.raw.types import StickerKeyword
```

Public access: `miniproto.raw.types.StickerKeyword`.

## Result family

[`StickerKeyword`](/reference/telegram/types/results/sticker-keyword/)

## Relationships

- Result family: [`StickerKeyword`](/reference/telegram/types/results/sticker-keyword/)
- Accepted by: [`messages.stickerSet`](/reference/telegram/types/messages/sticker-set/), [`stickerSetFullCovered`](/reference/telegram/types/base/sticker-set-full-covered/)

[Schema sources](/reference/telegram/#provenance)
