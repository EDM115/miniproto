---
title: "help.appConfig"
description: "Telegram type help.appConfig returning help.AppConfig."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.appConfig"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdd18782e"
---

## Signature

```tl
help.appConfig#dd18782e hash:int config:JSONValue = help.AppConfig;
```

## Result type

`help.AppConfig`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |
| config | JSONValue | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpAppConfig
```

Public access: `miniproto.raw.types.HelpAppConfig`.

## Result family

[`help.AppConfig`](/reference/telegram/types/results/help-app-config/)

## Relationships

- Result family: [`help.AppConfig`](/reference/telegram/types/results/help-app-config/)
- Related constructors: [`help.appConfigNotModified`](/reference/telegram/types/help/app-config-not-modified/)
- Returned by: [`help.getAppConfig()`](/reference/telegram/functions/help/get-app-config/)

[Schema sources](/reference/telegram/#provenance)
