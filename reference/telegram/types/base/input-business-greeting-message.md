# inputBusinessGreetingMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-business-greeting-message/

## Signature

```tl
inputBusinessGreetingMessage#0194cb3b shortcut_id:int recipients:InputBusinessRecipients no_activity_days:int = InputBusinessGreetingMessage;
```

## Result type

`InputBusinessGreetingMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| shortcut_id | int | — | — |  |
| recipients | InputBusinessRecipients | — | — |  |
| no_activity_days | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputBusinessGreetingMessage
```

Public access: `miniproto.raw.types.InputBusinessGreetingMessage`.

## Result family

[`InputBusinessGreetingMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-business-greeting-message.md)

## Relationships

- Result family: [`InputBusinessGreetingMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-business-greeting-message.md)
- Accepted by: [`account.updateBusinessGreetingMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-business-greeting-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
