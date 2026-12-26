# botProfileWidget

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-profile-widget/

## Signature

```tl
botProfileWidget#7c1a8022 flags:# can_query:flags.0?true background_query:flags.1?true payload:bytes public_data:flags.2?string public_data_hash:flags.2?long chat_data:flags.3?string = BotProfileWidget;
```

## Result type

`BotProfileWidget`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| can_query | flags.0?true | flags.0 | — |  |
| background_query | flags.1?true | flags.1 | — |  |
| payload | bytes | — | — |  |
| public_data | flags.2?string | flags.2 | — |  |
| public_data_hash | flags.2?long | flags.2 | — |  |
| chat_data | flags.3?string | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| can_query | 0 | Controlled by `flags`; present when this bit is set. |
| background_query | 1 | Controlled by `flags`; present when this bit is set. |
| public_data | 2 | Controlled by `flags`; present when this bit is set. |
| public_data_hash | 2 | Controlled by `flags`; present when this bit is set. |
| chat_data | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotProfileWidget
```

Public access: `miniproto.raw.types.BotProfileWidget`.

## Result family

[`BotProfileWidget`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-profile-widget.md)

## Relationships

- Result family: [`BotProfileWidget`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-profile-widget.md)
- Accepted by: [`updateBotProfileWidget`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-profile-widget.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
