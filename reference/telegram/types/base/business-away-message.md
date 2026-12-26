# businessAwayMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/business-away-message/

## Signature

```tl
businessAwayMessage#ef156a5c flags:# offline_only:flags.0?true shortcut_id:int schedule:BusinessAwayMessageSchedule recipients:BusinessRecipients = BusinessAwayMessage;
```

## Result type

`BusinessAwayMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| offline_only | flags.0?true | flags.0 | — |  |
| shortcut_id | int | — | — |  |
| schedule | BusinessAwayMessageSchedule | — | — |  |
| recipients | BusinessRecipients | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| offline_only | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BusinessAwayMessage
```

Public access: `miniproto.raw.types.BusinessAwayMessage`.

## Result family

[`BusinessAwayMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-away-message.md)

## Relationships

- Result family: [`BusinessAwayMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-away-message.md)
- Accepted by: [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
