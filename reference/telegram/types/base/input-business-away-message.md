# inputBusinessAwayMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-business-away-message/

## Signature

```tl
inputBusinessAwayMessage#832175e0 flags:# offline_only:flags.0?true shortcut_id:int schedule:BusinessAwayMessageSchedule recipients:InputBusinessRecipients = InputBusinessAwayMessage;
```

## Result type

`InputBusinessAwayMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| offline_only | flags.0?true | flags.0 | — |  |
| shortcut_id | int | — | — |  |
| schedule | BusinessAwayMessageSchedule | — | — |  |
| recipients | InputBusinessRecipients | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| offline_only | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBusinessAwayMessage
```

Public access: `miniproto.raw.types.InputBusinessAwayMessage`.

## Result family

[`InputBusinessAwayMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-business-away-message.md)

## Relationships

- Result family: [`InputBusinessAwayMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-business-away-message.md)
- Accepted by: [`account.updateBusinessAwayMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-business-away-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
