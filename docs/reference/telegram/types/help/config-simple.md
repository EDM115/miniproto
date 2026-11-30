---
title: "help.configSimple"
description: "Telegram type help.configSimple returning help.ConfigSimple."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.configSimple"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 234
schema_source: "tdlib"
constructor_id: "0x5a592a6c"
---

## Signature

```tl
help.configSimple#5a592a6c date:int expires:int rules:vector<AccessPointRule> = help.ConfigSimple;
```

## Result type

`help.ConfigSimple`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — |  |
| expires | int | — | — |  |
| rules | vector<AccessPointRule> | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpConfigSimple
```

Public access: `miniproto.raw.types.HelpConfigSimple`.

## Result family

[`help.ConfigSimple`](/reference/telegram/types/results/help-config-simple/)

## Relationships

- Result family: [`help.ConfigSimple`](/reference/telegram/types/results/help-config-simple/)
- No additional canonical relationships were found.

[Schema sources](/reference/telegram/#provenance)
