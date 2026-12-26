# help.getCountriesList()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/help/get-countries-list/

## Signature

```tl
help.getCountriesList#735787a8 lang_code:string hash:int = help.CountriesList;
```

## Result type

`help.CountriesList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_code | string | — | — |  |
| hash | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import HelpGetCountriesList
```

Public access: `miniproto.raw.functions.HelpGetCountriesList`.

## Result family

[`help.CountriesList`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-countries-list.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`help.CountriesList`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-countries-list.md)
Known selected constructors: [`help.countriesList`](https://edm115.github.io/miniproto/reference/telegram/types/help/countries-list.md), [`help.countriesListNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/help/countries-list-not-modified.md)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
