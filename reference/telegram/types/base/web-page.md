# webPage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/web-page/

## Signature

```tl
webPage#e89c45b2 flags:# has_large_media:flags.13?true video_cover_photo:flags.14?true id:long url:string display_url:string hash:int type:flags.0?string site_name:flags.1?string title:flags.2?string description:flags.3?string photo:flags.4?Photo embed_url:flags.5?string embed_type:flags.5?string embed_width:flags.6?int embed_height:flags.6?int duration:flags.7?int author:flags.8?string document:flags.9?Document cached_page:flags.10?Page attributes:flags.12?Vector<WebPageAttribute> = WebPage;
```

## Result type

`WebPage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_large_media | flags.13?true | flags.13 | — |  |
| video_cover_photo | flags.14?true | flags.14 | — |  |
| id | long | — | — |  |
| url | string | — | — |  |
| display_url | string | — | — |  |
| hash | int | — | — |  |
| type | flags.0?string | flags.0 | — |  |
| site_name | flags.1?string | flags.1 | — |  |
| title | flags.2?string | flags.2 | — |  |
| description | flags.3?string | flags.3 | — |  |
| photo | flags.4?Photo | flags.4 | — |  |
| embed_url | flags.5?string | flags.5 | — |  |
| embed_type | flags.5?string | flags.5 | — |  |
| embed_width | flags.6?int | flags.6 | — |  |
| embed_height | flags.6?int | flags.6 | — |  |
| duration | flags.7?int | flags.7 | — |  |
| author | flags.8?string | flags.8 | — |  |
| document | flags.9?Document | flags.9 | — |  |
| cached_page | flags.10?Page | flags.10 | — |  |
| attributes | flags.12?Vector<WebPageAttribute> | flags.12 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_large_media | 13 | Controlled by `flags`; present when this bit is set. |
| video_cover_photo | 14 | Controlled by `flags`; present when this bit is set. |
| type | 0 | Controlled by `flags`; present when this bit is set. |
| site_name | 1 | Controlled by `flags`; present when this bit is set. |
| title | 2 | Controlled by `flags`; present when this bit is set. |
| description | 3 | Controlled by `flags`; present when this bit is set. |
| photo | 4 | Controlled by `flags`; present when this bit is set. |
| embed_url | 5 | Controlled by `flags`; present when this bit is set. |
| embed_type | 5 | Controlled by `flags`; present when this bit is set. |
| embed_width | 6 | Controlled by `flags`; present when this bit is set. |
| embed_height | 6 | Controlled by `flags`; present when this bit is set. |
| duration | 7 | Controlled by `flags`; present when this bit is set. |
| author | 8 | Controlled by `flags`; present when this bit is set. |
| document | 9 | Controlled by `flags`; present when this bit is set. |
| cached_page | 10 | Controlled by `flags`; present when this bit is set. |
| attributes | 12 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WebPage
```

Public access: `miniproto.raw.types.WebPage`.

## Result family

[`WebPage`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page.md)

## Relationships

- Result family: [`WebPage`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page.md)
- Related constructors: [`webPageEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-empty.md), [`webPageNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-not-modified.md), [`webPagePending`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-pending.md)
- Accepted by: [`messageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-web-page.md), [`messages.webPage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page.md), [`updateChannelWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-channel-web-page.md), [`updateWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-web-page.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
