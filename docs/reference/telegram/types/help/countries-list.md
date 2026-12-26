---
title: "help.countriesList"
description: "Telegram type help.countriesList returning help.CountriesList."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.countriesList"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x87d0759e"
---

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

[`help.CountriesList`](/reference/telegram/types/results/help-countries-list/)

## Relationships

- Result family: [`help.CountriesList`](/reference/telegram/types/results/help-countries-list/)
- Related constructors: [`help.countriesListNotModified`](/reference/telegram/types/help/countries-list-not-modified/)
- Returned by: [`help.getCountriesList()`](/reference/telegram/functions/help/get-countries-list/)

[Schema sources](/reference/telegram/#provenance)
