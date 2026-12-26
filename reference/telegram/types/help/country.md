# help.country

Source: https://edm115.github.io/miniproto/reference/telegram/types/help/country/

## Signature

```tl
help.country#c3878e23 flags:# hidden:flags.0?true iso2:string default_name:string name:flags.1?string country_codes:Vector<help.CountryCode> = help.Country;
```

## Result type

`help.Country`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| hidden | flags.0?true | flags.0 | — |  |
| iso2 | string | — | — |  |
| default_name | string | — | — |  |
| name | flags.1?string | flags.1 | — |  |
| country_codes | Vector<help.CountryCode> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| hidden | 0 | Controlled by `flags`; present when this bit is set. |
| name | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import HelpCountry
```

Public access: `miniproto.raw.types.HelpCountry`.

## Result family

[`help.Country`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-country.md)

## Relationships

- Result family: [`help.Country`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-country.md)
- Accepted by: [`help.countriesList`](https://edm115.github.io/miniproto/reference/telegram/types/help/countries-list.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
