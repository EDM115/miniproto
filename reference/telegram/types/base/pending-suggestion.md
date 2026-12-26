# pendingSuggestion

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/pending-suggestion/

## Signature

```tl
pendingSuggestion#e7e82e12 suggestion:string title:TextWithEntities description:TextWithEntities url:string = PendingSuggestion;
```

## Result type

`PendingSuggestion`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| suggestion | string | — | — |  |
| title | TextWithEntities | — | — |  |
| description | TextWithEntities | — | — |  |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import PendingSuggestion
```

Public access: `miniproto.raw.types.PendingSuggestion`.

## Result family

[`PendingSuggestion`](https://edm115.github.io/miniproto/reference/telegram/types/results/pending-suggestion.md)

## Relationships

- Result family: [`PendingSuggestion`](https://edm115.github.io/miniproto/reference/telegram/types/results/pending-suggestion.md)
- Accepted by: [`help.promoData`](https://edm115.github.io/miniproto/reference/telegram/types/help/promo-data.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
