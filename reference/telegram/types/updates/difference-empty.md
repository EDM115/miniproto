# updates.differenceEmpty

Source: https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-empty/

## Signature

```tl
updates.differenceEmpty#5d75a138 date:int seq:int = updates.Difference;
```

## Result type

`updates.Difference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — |  |
| seq | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import UpdatesDifferenceEmpty
```

Public access: `miniproto.raw.types.UpdatesDifferenceEmpty`.

## Result family

[`updates.Difference`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-difference.md)

## Relationships

- Result family: [`updates.Difference`](https://edm115.github.io/miniproto/reference/telegram/types/results/updates-difference.md)
- Related constructors: [`updates.difference`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference.md), [`updates.differenceSlice`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-slice.md), [`updates.differenceTooLong`](https://edm115.github.io/miniproto/reference/telegram/types/updates/difference-too-long.md)
- Returned by: [`updates.getDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/updates/get-difference.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
