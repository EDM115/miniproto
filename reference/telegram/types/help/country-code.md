# help.countryCode

Source: https://edm115.github.io/miniproto/reference/telegram/types/help/country-code/

## Signature

```tl
help.countryCode#4203c5ef flags:# country_code:string prefixes:flags.0?Vector<string> patterns:flags.1?Vector<string> = help.CountryCode;
```

## Result type

`help.CountryCode`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| country_code | string | — | — |  |
| prefixes | flags.0?Vector<string> | flags.0 | — |  |
| patterns | flags.1?Vector<string> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| prefixes | 0 | Controlled by `flags`; present when this bit is set. |
| patterns | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import HelpCountryCode
```

Public access: `miniproto.raw.types.HelpCountryCode`.

## Result family

[`help.CountryCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-country-code.md)

## Relationships

- Result family: [`help.CountryCode`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-country-code.md)
- Accepted by: [`help.country`](https://edm115.github.io/miniproto/reference/telegram/types/help/country.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
