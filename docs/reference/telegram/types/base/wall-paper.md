---
title: "wallPaper"
description: "Telegram type wallPaper returning WallPaper."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallPaper"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa437c3ed"
---

## Signature

```tl
wallPaper#a437c3ed id:long flags:# creator:flags.0?true default:flags.1?true pattern:flags.3?true dark:flags.4?true access_hash:long slug:string document:Document settings:flags.2?WallPaperSettings = WallPaper;
```

## Result type

`WallPaper`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| flags | # | flag word | — |  |
| creator | flags.0?true | flags.0 | — |  |
| default | flags.1?true | flags.1 | — |  |
| pattern | flags.3?true | flags.3 | — |  |
| dark | flags.4?true | flags.4 | — |  |
| access_hash | long | — | — |  |
| slug | string | — | — |  |
| document | Document | — | — |  |
| settings | flags.2?WallPaperSettings | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| creator | 0 | Controlled by `flags`; present when this bit is set. |
| default | 1 | Controlled by `flags`; present when this bit is set. |
| pattern | 3 | Controlled by `flags`; present when this bit is set. |
| dark | 4 | Controlled by `flags`; present when this bit is set. |
| settings | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WallPaper
```

Public access: `miniproto.raw.types.WallPaper`.

## Result family

[`WallPaper`](/reference/telegram/types/results/wall-paper/)

## Relationships

- Result family: [`WallPaper`](/reference/telegram/types/results/wall-paper/)
- Related constructors: [`wallPaperNoFile`](/reference/telegram/types/base/wall-paper-no-file/)
- Accepted by: [`account.wallPapers`](/reference/telegram/types/account/wall-papers/), [`channelAdminLogEventActionChangeWallpaper`](/reference/telegram/types/base/channel-admin-log-event-action-change-wallpaper/), [`channelFull`](/reference/telegram/types/base/channel-full/), [`messageActionSetChatWallPaper`](/reference/telegram/types/base/message-action-set-chat-wall-paper/), [`themeSettings`](/reference/telegram/types/base/theme-settings/), [`updatePeerWallpaper`](/reference/telegram/types/base/update-peer-wallpaper/), [`userFull`](/reference/telegram/types/base/user-full/)
- Returned by: [`account.getMultiWallPapers()`](/reference/telegram/functions/account/get-multi-wall-papers/), [`account.getWallPaper()`](/reference/telegram/functions/account/get-wall-paper/), [`account.uploadWallPaper()`](/reference/telegram/functions/account/upload-wall-paper/)

[Schema sources](/reference/telegram/#provenance)
