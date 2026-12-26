# updates.state

Source: https://edm115.github.io/miniproto/reference/telegram/types/updates/state/

## Signature

```tl
updates.state#a56c2a3e pts:int qts:int date:int seq:int unread_count:int = updates.State;
```

## Result type

`updates.State`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| pts | int | — | — |  |
| qts | int | — | — |  |
| date | int | — | — |  |
| seq | int | — | — |  |
| unread_count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import UpdatesState
```

Public access: `miniproto.raw.types.UpdatesState`.

## Result family

[`updates.State`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-state.md)

## Relationships

- Result family: [`updates.State`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-state.md)
- Accepted by: [`messages.peerDialogs`](https://edm115.github.io/miniproto/reference/telegram/types/messages/peer-dialogs.md), [`updates.difference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference.md), [`updates.differenceSlice`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-slice.md)
- Returned by: [`updates.getState()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-state.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
