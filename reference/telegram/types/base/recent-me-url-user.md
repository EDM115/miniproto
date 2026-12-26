# recentMeUrlUser

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/recent-me-url-user/

## Signature

```tl
recentMeUrlUser#b92c09e2 url:string user_id:long = RecentMeUrl;
```

## Result type

`RecentMeUrl`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| user_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import RecentMeUrlUser
```

Public access: `miniproto.raw.types.RecentMeUrlUser`.

## Result family

[`RecentMeUrl`](https://edm115.github.io/miniproto/reference/telegram/types/results/recent-me-url.md)

## Relationships

- Result family: [`RecentMeUrl`](https://edm115.github.io/miniproto/reference/telegram/types/results/recent-me-url.md)
- Related constructors: [`recentMeUrlChat`](https://edm115.github.io/miniproto/reference/telegram/types/base/recent-me-url-chat.md), [`recentMeUrlChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/recent-me-url-chat-invite.md), [`recentMeUrlStickerSet`](https://edm115.github.io/miniproto/reference/telegram/types/base/recent-me-url-sticker-set.md), [`recentMeUrlUnknown`](https://edm115.github.io/miniproto/reference/telegram/types/base/recent-me-url-unknown.md)
- Accepted by: [`help.recentMeUrls`](https://edm115.github.io/miniproto/reference/telegram/types/help/recent-me-urls.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
