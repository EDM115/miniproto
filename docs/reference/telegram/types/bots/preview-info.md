---
title: "bots.previewInfo"
description: "Telegram type bots.previewInfo returning bots.PreviewInfo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "bots.previewInfo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "bots"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0ca71d64"
---

## Signature

```tl
bots.previewInfo#0ca71d64 media:Vector<BotPreviewMedia> lang_codes:Vector<string> = bots.PreviewInfo;
```

## Result type

`bots.PreviewInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| media | Vector<BotPreviewMedia> | — | — |  |
| lang_codes | Vector<string> | — | — |  |

## Python binding

```python
from miniproto.raw.types import BotsPreviewInfo
```

Public access: `miniproto.raw.types.BotsPreviewInfo`.

## Result family

[`bots.PreviewInfo`](/reference/telegram/types/results/bots-preview-info/)

## Relationships

- Result family: [`bots.PreviewInfo`](/reference/telegram/types/results/bots-preview-info/)
- Returned by: [`bots.getPreviewInfo()`](/reference/telegram/functions/bots/get-preview-info/)

[Schema sources](/reference/telegram/#provenance)
