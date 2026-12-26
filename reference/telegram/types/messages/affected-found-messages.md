# messages.affectedFoundMessages

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/affected-found-messages/

## Signature

```tl
messages.affectedFoundMessages#ef8d3e6c pts:int pts_count:int offset:int messages:Vector<int> = messages.AffectedFoundMessages;
```

## Result type

`messages.AffectedFoundMessages`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| pts | int | — | — |  |
| pts_count | int | — | — |  |
| offset | int | — | — |  |
| messages | Vector<int> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesAffectedFoundMessages
```

Public access: `miniproto.raw.types.MessagesAffectedFoundMessages`.

## Result family

[`messages.AffectedFoundMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-affected-found-messages.md)

## Relationships

- Result family: [`messages.AffectedFoundMessages`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-affected-found-messages.md)
- Returned by: [`messages.deletePhoneCallHistory()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/delete-phone-call-history.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
