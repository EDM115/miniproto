---
title: "help.getCountriesList"
description: "Telegram function help.getCountriesList() returning help.CountriesList."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "help.getCountriesList"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x735787a8"
---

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

[`help.CountriesList`](/reference/telegram/types/results/help-countries-list/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`help.CountriesList`](/reference/telegram/types/results/help-countries-list/)
Known selected constructors: [`help.countriesList`](/reference/telegram/types/help/countries-list/), [`help.countriesListNotModified`](/reference/telegram/types/help/countries-list-not-modified/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)
