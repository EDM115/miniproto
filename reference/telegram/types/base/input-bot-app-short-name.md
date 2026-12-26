# inputBotAppShortName

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-app-short-name/

## Signature

```tl
inputBotAppShortName#908c0407 bot_id:InputUser short_name:string = InputBotApp;
```

## Result type

`InputBotApp`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| bot_id | InputUser | — | — |  |
| short_name | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputBotAppShortName
```

Public access: `miniproto.raw.types.InputBotAppShortName`.

## Result family

[`InputBotApp`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-app.md)

## Relationships

- Result family: [`InputBotApp`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-bot-app.md)
- Related constructors: [`inputBotAppID`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-app-id.md)
- Accepted by: [`messages.getBotApp()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-app.md), [`messages.requestAppWebView()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/request-app-web-view.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
