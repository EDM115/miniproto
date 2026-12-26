# wallPaperNoFile

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wall-paper-no-file/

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

[`WallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/results/wall-paper.md)

## Relationships

- Result family: [`WallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/results/wall-paper.md)
- Related constructors: [`wallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/wall-paper.md)
- Accepted by: [`account.wallPapers`](https://edm115.github.io/miniproto/reference/telegram/types/account/wall-papers.md), [`channelAdminLogEventActionChangeWallpaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-change-wallpaper.md), [`channelFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-full.md), [`messageActionSetChatWallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-set-chat-wall-paper.md), [`themeSettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/theme-settings.md), [`updatePeerWallpaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-peer-wallpaper.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)
- Returned by: [`account.getMultiWallPapers()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-multi-wall-papers.md), [`account.getWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-wall-paper.md), [`account.uploadWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-wall-paper.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
