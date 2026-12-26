# webPageEmpty

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-empty/

## Signature

```tl
webPageEmpty#211a1788 flags:# id:long url:flags.0?string = WebPage;
```

## Result type

`WebPage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | long | — | — |  |
| url | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| url | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WebPageEmpty
```

Public access: `miniproto.raw.types.WebPageEmpty`.

## Result family

[`WebPage`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page.md)

## Relationships

- Result family: [`WebPage`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-page.md)
- Related constructors: [`webPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page.md), [`webPageNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-not-modified.md), [`webPagePending`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-pending.md)
- Accepted by: [`messageMediaWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-web-page.md), [`messages.webPage`](https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page.md), [`updateChannelWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-channel-web-page.md), [`updateWebPage`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-web-page.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
