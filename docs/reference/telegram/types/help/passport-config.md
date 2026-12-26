---
title: "help.passportConfig"
description: "Telegram type help.passportConfig returning help.PassportConfig."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.passportConfig"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa098d6af"
---

## Signature

```tl
help.passportConfig#a098d6af hash:int countries_langs:DataJSON = help.PassportConfig;
```

## Result type

`help.PassportConfig`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |
| countries_langs | DataJSON | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpPassportConfig
```

Public access: `miniproto.raw.types.HelpPassportConfig`.

## Result family

[`help.PassportConfig`](/reference/telegram/types/results/help-passport-config/)

## Relationships

- Result family: [`help.PassportConfig`](/reference/telegram/types/results/help-passport-config/)
- Related constructors: [`help.passportConfigNotModified`](/reference/telegram/types/help/passport-config-not-modified/)
- Returned by: [`help.getPassportConfig()`](/reference/telegram/functions/help/get-passport-config/)

[Schema sources](/reference/telegram/#provenance)
