---
title: "messages.stickerSetInstallResultArchive"
description: "Telegram type messages.stickerSetInstallResultArchive returning messages.StickerSetInstallResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.stickerSetInstallResultArchive"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x35e410a8"
---

## Signature

```tl
messages.stickerSetInstallResultArchive#35e410a8 sets:Vector<StickerSetCovered> = messages.StickerSetInstallResult;
```

## Result type

`messages.StickerSetInstallResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| sets | Vector<StickerSetCovered> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesStickerSetInstallResultArchive
```

Public access: `miniproto.raw.types.MessagesStickerSetInstallResultArchive`.

## Result family

[`messages.StickerSetInstallResult`](/reference/telegram/types/results/messages-sticker-set-install-result/)

## Relationships

- Result family: [`messages.StickerSetInstallResult`](/reference/telegram/types/results/messages-sticker-set-install-result/)
- Related constructors: [`messages.stickerSetInstallResultSuccess`](/reference/telegram/types/messages/sticker-set-install-result-success/)
- Returned by: [`messages.installStickerSet()`](/reference/telegram/functions/messages/install-sticker-set/)

[Schema sources](/reference/telegram/#provenance)
