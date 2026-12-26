---
title: "webViewResultUrl"
description: "Telegram type webViewResultUrl returning WebViewResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "webViewResultUrl"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4d22ff98"
---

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

[`WebViewResult`](/reference/telegram/types/results/web-view-result/)

## Relationships

- Result family: [`WebViewResult`](/reference/telegram/types/results/web-view-result/)
- Returned by: [`messages.requestAppWebView()`](/reference/telegram/functions/messages/request-app-web-view/), [`messages.requestChatJoinWebView()`](/reference/telegram/functions/messages/request-chat-join-web-view/), [`messages.requestMainWebView()`](/reference/telegram/functions/messages/request-main-web-view/), [`messages.requestSimpleWebView()`](/reference/telegram/functions/messages/request-simple-web-view/), [`messages.requestWebView()`](/reference/telegram/functions/messages/request-web-view/)

[Schema sources](/reference/telegram/#provenance)
