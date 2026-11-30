---
title: "help.country"
description: "Telegram type help.country returning help.Country."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.country"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc3878e23"
---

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

[`help.Country`](/reference/telegram/types/results/help-country/)

## Relationships

- Result family: [`help.Country`](/reference/telegram/types/results/help-country/)
- Accepted by: [`help.countriesList`](/reference/telegram/types/help/countries-list/)

[Schema sources](/reference/telegram/#provenance)
