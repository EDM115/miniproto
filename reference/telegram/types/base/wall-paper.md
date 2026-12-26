# wallPaper

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wall-paper/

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

[`WallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/results/wall-paper.md)

## Relationships

- Result family: [`WallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/results/wall-paper.md)
- Related constructors: [`wallPaperNoFile`](https://edm115.github.io/miniproto/reference/telegram/types/base/wall-paper-no-file.md)
- Accepted by: [`account.wallPapers`](https://edm115.github.io/miniproto/reference/telegram/types/account/wall-papers.md), [`channelAdminLogEventActionChangeWallpaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-admin-log-event-action-change-wallpaper.md), [`channelFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/channel-full.md), [`messageActionSetChatWallPaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-set-chat-wall-paper.md), [`themeSettings`](https://edm115.github.io/miniproto/reference/telegram/types/base/theme-settings.md), [`updatePeerWallpaper`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-peer-wallpaper.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)
- Returned by: [`account.getMultiWallPapers()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-multi-wall-papers.md), [`account.getWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-wall-paper.md), [`account.uploadWallPaper()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-wall-paper.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
