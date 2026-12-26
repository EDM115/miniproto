# receivedNotifyMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/received-notify-message/

## Signature

```tl
receivedNotifyMessage#a384b779 id:int flags:int = ReceivedNotifyMessage;
```

## Result type

`ReceivedNotifyMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |
| flags | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ReceivedNotifyMessage
```

Public access: `miniproto.raw.types.ReceivedNotifyMessage`.

## Result family

[`ReceivedNotifyMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/received-notify-message.md)

## Relationships

- Result family: [`ReceivedNotifyMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/received-notify-message.md)
- Returned by: [`messages.receivedMessages()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/received-messages.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
