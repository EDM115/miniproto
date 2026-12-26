# readParticipantDate

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/read-participant-date/

## Signature

```tl
readParticipantDate#4a4ff172 user_id:long date:int = ReadParticipantDate;
```

## Result type

`ReadParticipantDate`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| user_id | long | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ReadParticipantDate
```

Public access: `miniproto.raw.types.ReadParticipantDate`.

## Result family

[`ReadParticipantDate`](https://edm115.github.io/miniproto/reference/telegram/types/results/read-participant-date.md)

## Relationships

- Result family: [`ReadParticipantDate`](https://edm115.github.io/miniproto/reference/telegram/types/results/read-participant-date.md)
- Returned by: [`messages.getMessageReadParticipants()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-message-read-participants.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
