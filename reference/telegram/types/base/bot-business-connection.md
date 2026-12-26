# botBusinessConnection

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-business-connection/

## Signature

```tl
botBusinessConnection#8f34b2f5 flags:# disabled:flags.1?true connection_id:string user_id:long dc_id:int date:int rights:flags.2?BusinessBotRights = BotBusinessConnection;
```

## Result type

`BotBusinessConnection`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| disabled | flags.1?true | flags.1 | — |  |
| connection_id | string | — | — |  |
| user_id | long | — | — |  |
| dc_id | int | — | — |  |
| date | int | — | — |  |
| rights | flags.2?BusinessBotRights | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| disabled | 1 | Controlled by `flags`; present when this bit is set. |
| rights | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotBusinessConnection
```

Public access: `miniproto.raw.types.BotBusinessConnection`.

## Result family

[`BotBusinessConnection`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-business-connection.md)

## Relationships

- Result family: [`BotBusinessConnection`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-business-connection.md)
- Accepted by: [`updateBotBusinessConnect`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-business-connect.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
