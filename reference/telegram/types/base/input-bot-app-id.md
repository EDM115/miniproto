# inputBotAppID

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-app-id/

## Signature

```tl
inputBotAppID#a920bd7a id:long access_hash:long = InputBotApp;
```

## Result type

`InputBotApp`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputBotAppID
```

Public access: `miniproto.raw.types.InputBotAppID`.

## Result family

[`InputBotApp`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-app.md)

## Relationships

- Result family: [`InputBotApp`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-app.md)
- Related constructors: [`inputBotAppShortName`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-app-short-name.md)
- Accepted by: [`messages.getBotApp()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-app.md), [`messages.requestAppWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-app-web-view.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
