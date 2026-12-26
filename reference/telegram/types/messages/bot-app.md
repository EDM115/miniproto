# messages.botApp

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/bot-app/

## Signature

```tl
messages.botApp#eb50adf5 flags:# inactive:flags.0?true request_write_access:flags.1?true has_settings:flags.2?true app:BotApp = messages.BotApp;
```

## Result type

`messages.BotApp`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| inactive | flags.0?true | flags.0 | — |  |
| request_write_access | flags.1?true | flags.1 | — |  |
| has_settings | flags.2?true | flags.2 | — |  |
| app | BotApp | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| inactive | 0 | Controlled by `flags`; present when this bit is set. |
| request_write_access | 1 | Controlled by `flags`; present when this bit is set. |
| has_settings | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesBotApp
```

Public access: `miniproto.raw.types.MessagesBotApp`.

## Result family

[`messages.BotApp`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-bot-app.md)

## Relationships

- Result family: [`messages.BotApp`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-bot-app.md)
- Returned by: [`messages.getBotApp()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-bot-app.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
