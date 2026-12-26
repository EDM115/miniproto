# webPageNotModified

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-not-modified/

## Signature

```tl
webPageNotModified#7311ca11 flags:# cached_page_views:flags.0?int = WebPage;
```

## Result type

`WebPage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| cached_page_views | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| cached_page_views | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WebPageNotModified
```

Public access: `miniproto.raw.types.WebPageNotModified`.

## Result family

[`WebPage`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page.md)

## Relationships

- Result family: [`WebPage`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page.md)
- Related constructors: [`webPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page.md), [`webPageEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-empty.md), [`webPagePending`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-pending.md)
- Accepted by: [`messageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-web-page.md), [`messages.webPage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page.md), [`updateChannelWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-channel-web-page.md), [`updateWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-web-page.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
