---
title: "help.getAppConfig"
description: "Telegram function help.getAppConfig() returning help.AppConfig."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "help.getAppConfig"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x61e3f854"
---

## Signature

```tl
help.getAppConfig#61e3f854 hash:int = help.AppConfig;
```

## Result type

`help.AppConfig`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import HelpGetAppConfig
```

Public access: `miniproto.raw.functions.HelpGetAppConfig`.

## Result family

[`help.AppConfig`](/reference/telegram/types/results/help-app-config/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`help.AppConfig`](/reference/telegram/types/results/help-app-config/)
Known selected constructors: [`help.appConfig`](/reference/telegram/types/help/app-config/), [`help.appConfigNotModified`](/reference/telegram/types/help/app-config-not-modified/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)
