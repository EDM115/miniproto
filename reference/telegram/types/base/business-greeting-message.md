# businessGreetingMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/business-greeting-message/

## Signature

```tl
businessGreetingMessage#e519abab shortcut_id:int recipients:BusinessRecipients no_activity_days:int = BusinessGreetingMessage;
```

## Result type

`BusinessGreetingMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| shortcut_id | int | — | — |  |
| recipients | BusinessRecipients | — | — |  |
| no_activity_days | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import BusinessGreetingMessage
```

Public access: `miniproto.raw.types.BusinessGreetingMessage`.

## Result family

[`BusinessGreetingMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-greeting-message.md)

## Relationships

- Result family: [`BusinessGreetingMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/business-greeting-message.md)
- Accepted by: [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
