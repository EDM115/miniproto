---
title: "wallPaperNoFile"
description: "Telegram type wallPaperNoFile returning WallPaper."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallPaperNoFile"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe0804116"
---

## Signature

```tl
wallPaperNoFile#e0804116 id:long flags:# default:flags.1?true dark:flags.4?true settings:flags.2?WallPaperSettings = WallPaper;
```

## Result type

`WallPaper`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| flags | # | flag word | — |  |
| default | flags.1?true | flags.1 | — |  |
| dark | flags.4?true | flags.4 | — |  |
| settings | flags.2?WallPaperSettings | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| default | 1 | Controlled by `flags`; present when this bit is set. |
| dark | 4 | Controlled by `flags`; present when this bit is set. |
| settings | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WallPaperNoFile
```

Public access: `miniproto.raw.types.WallPaperNoFile`.

## Result family

[`WallPaper`](/reference/telegram/types/results/wall-paper/)

## Relationships

- Result family: [`WallPaper`](/reference/telegram/types/results/wall-paper/)
- Related constructors: [`wallPaper`](/reference/telegram/types/base/wall-paper/)
- Accepted by: [`account.wallPapers`](/reference/telegram/types/account/wall-papers/), [`channelAdminLogEventActionChangeWallpaper`](/reference/telegram/types/base/channel-admin-log-event-action-change-wallpaper/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`messageActionSetChatWallPaper`](/reference/telegram/types/base/message-action-set-chat-wall-paper/), [`themeSettings`](/reference/telegram/types/base/theme-settings/), [`updatePeerWallpaper`](/reference/telegram/types/base/update-peer-wallpaper/), [`userFull`](/reference/telegram/types/base/user-full/)
- Returned by: [`account.getMultiWallPapers()`](/reference/telegram/functions/account/get-multi-wall-papers/), [`account.getWallPaper()`](/reference/telegram/functions/account/get-wall-paper/), [`account.uploadWallPaper()`](/reference/telegram/functions/account/upload-wall-paper/)

[Schema sources](/reference/telegram/#provenance)
