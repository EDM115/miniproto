# webPagePending

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-pending/

## Signature

```tl
webPagePending#b0d13e47 flags:# id:long url:flags.0?string date:int = WebPage;
```

## Result type

`WebPage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | long | — | — |  |
| url | flags.0?string | flags.0 | — |  |
| date | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| url | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WebPagePending
```

Public access: `miniproto.raw.types.WebPagePending`.

## Result family

[`WebPage`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page.md)

## Relationships

- Result family: [`WebPage`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page.md)
- Related constructors: [`webPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page.md), [`webPageEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-empty.md), [`webPageNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-not-modified.md)
- Accepted by: [`messageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-web-page.md), [`messages.webPage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page.md), [`updateChannelWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-channel-web-page.md), [`updateWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-web-page.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
