# help.countriesList

Source: https://edm115.github.io/miniproto/reference/telegram/types/help/countries-list/

## Signature

```tl
help.countriesList#87d0759e countries:Vector<help.Country> hash:int = help.CountriesList;
```

## Result type

`help.CountriesList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| countries | Vector<help.Country> | — | — |  |
| hash | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpCountriesList
```

Public access: `miniproto.raw.types.HelpCountriesList`.

## Result family

[`help.CountriesList`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-countries-list.md)

## Relationships

- Result family: [`help.CountriesList`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-countries-list.md)
- Related constructors: [`help.countriesListNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/help/countries-list-not-modified.md)
- Returned by: [`help.getCountriesList()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/get-countries-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
