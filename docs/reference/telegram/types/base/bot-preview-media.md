---
title: "botPreviewMedia"
description: "Telegram type botPreviewMedia returning BotPreviewMedia."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botPreviewMedia"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x23e91ba3"
---

## Signature

```tl
botPreviewMedia#23e91ba3 date:int media:MessageMedia = BotPreviewMedia;
```

## Result type

`BotPreviewMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — |  |
| media | MessageMedia | — | — |  |

## Python binding

```python
from miniproto.raw.types import BotPreviewMedia
```

Public access: `miniproto.raw.types.BotPreviewMedia`.

## Result family

[`BotPreviewMedia`](/reference/telegram/types/results/bot-preview-media/)

## Relationships

- Result family: [`BotPreviewMedia`](/reference/telegram/types/results/bot-preview-media/)
- Accepted by: [`bots.previewInfo`](/reference/telegram/types/bots/preview-info/)
- Returned by: [`bots.addPreviewMedia()`](/reference/telegram/functions/bots/add-preview-media/), [`bots.editPreviewMedia()`](/reference/telegram/functions/bots/edit-preview-media/), [`bots.getPreviewMedias()`](/reference/telegram/functions/bots/get-preview-medias/)

[Schema sources](/reference/telegram/#provenance)
