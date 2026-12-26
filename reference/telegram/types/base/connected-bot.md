# connectedBot

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/connected-bot/

## Signature

```tl
connectedBot#033ed001 flags:# bot_id:long recipients:BusinessBotRecipients rights:BusinessBotRights device:flags.0?string date:flags.1?int location:flags.2?string = ConnectedBot;
```

## Result type

`ConnectedBot`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| bot_id | long | — | — |  |
| recipients | BusinessBotRecipients | — | — |  |
| rights | BusinessBotRights | — | — |  |
| device | flags.0?string | flags.0 | — |  |
| date | flags.1?int | flags.1 | — |  |
| location | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| device | 0 | Controlled by `flags`; present when this bit is set. |
| date | 1 | Controlled by `flags`; present when this bit is set. |
| location | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ConnectedBot
```

Public access: `miniproto.raw.types.ConnectedBot`.

## Result family

[`ConnectedBot`](https://edm115.github.io/miniproto/reference/telegram/types/results/connected-bot.md)

## Relationships

- Result family: [`ConnectedBot`](https://edm115.github.io/miniproto/reference/telegram/types/results/connected-bot.md)
- Accepted by: [`account.connectedBots`](https://edm115.github.io/miniproto/reference/telegram/types/account/connected-bots.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
