---
title: "help.countryCode"
description: "Telegram type help.countryCode returning help.CountryCode."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.countryCode"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 234
schema_source: "tdlib"
constructor_id: "0x4203c5ef"
---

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

[`help.CountryCode`](/reference/telegram/types/results/help-country-code/)

## Relationships

- Result family: [`help.CountryCode`](/reference/telegram/types/results/help-country-code/)
- Accepted by: [`help.country`](/reference/telegram/types/help/country/)

[Schema sources](/reference/telegram/#provenance)
