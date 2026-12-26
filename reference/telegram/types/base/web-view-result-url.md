# webViewResultUrl

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/web-view-result-url/

## Signature

```tl
webViewResultUrl#4d22ff98 flags:# fullsize:flags.1?true fullscreen:flags.2?true same_origin:flags.3?true query_id:flags.0?long url:string = WebViewResult;
```

## Result type

`WebViewResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| fullsize | flags.1?true | flags.1 | — |  |
| fullscreen | flags.2?true | flags.2 | — |  |
| same_origin | flags.3?true | flags.3 | — |  |
| query_id | flags.0?long | flags.0 | — |  |
| url | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| fullsize | 1 | Controlled by `flags`; present when this bit is set. |
| fullscreen | 2 | Controlled by `flags`; present when this bit is set. |
| same_origin | 3 | Controlled by `flags`; present when this bit is set. |
| query_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WebViewResultUrl
```

Public access: `miniproto.raw.types.WebViewResultUrl`.

## Result family

[`WebViewResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-view-result.md)

## Relationships

- Result family: [`WebViewResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-view-result.md)
- Returned by: [`messages.requestAppWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-app-web-view.md), [`messages.requestChatJoinWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-chat-join-web-view.md), [`messages.requestMainWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-main-web-view.md), [`messages.requestSimpleWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-simple-web-view.md), [`messages.requestWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-web-view.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
