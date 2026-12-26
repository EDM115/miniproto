# searchResultPosition

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/search-result-position/

## Signature

```tl
searchResultPosition#7f648b67 msg_id:int date:int offset:int = SearchResultsPosition;
```

## Result type

`SearchResultsPosition`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| msg_id | int | — | — |  |
| date | int | — | — |  |
| offset | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import SearchResultPosition
```

Public access: `miniproto.raw.types.SearchResultPosition`.

## Result family

[`SearchResultsPosition`](https://edm115.github.io/miniproto/reference/telegram/types/results/search-results-position.md)

## Relationships

- Result family: [`SearchResultsPosition`](https://edm115.github.io/miniproto/reference/telegram/types/results/search-results-position.md)
- Accepted by: [`messages.searchResultsPositions`](https://edm115.github.io/miniproto/reference/telegram/types/messages/search-results-positions.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
