# botApp

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-app/

## Signature

```tl
botApp#95fcd1d6 flags:# id:long access_hash:long short_name:string title:string description:string photo:Photo document:flags.0?Document hash:long = BotApp;
```

## Result type

`BotApp`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| short_name | string | — | — |  |
| title | string | — | — |  |
| description | string | — | — |  |
| photo | Photo | — | — |  |
| document | flags.0?Document | flags.0 | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| document | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotApp
```

Public access: `miniproto.raw.types.BotApp`.

## Result family

[`BotApp`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-app.md)

## Relationships

- Result family: [`BotApp`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-app.md)
- Related constructors: [`botAppNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/base/bot-app-not-modified.md)
- Accepted by: [`messageActionBotAllowed`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-bot-allowed.md), [`messages.botApp`](https://edm115.github.io/miniproto/reference/telegram/types/messages/bot-app.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
