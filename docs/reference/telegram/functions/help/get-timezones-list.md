---
title: "help.getTimezonesList"
description: "Telegram function help.getTimezonesList() returning help.TimezonesList."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "help.getTimezonesList"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x49b30240"
---

## Signature

```tl
help.getTimezonesList#49b30240 hash:int = help.TimezonesList;
```

## Result type

`help.TimezonesList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import HelpGetTimezonesList
```

Public access: `miniproto.raw.functions.HelpGetTimezonesList`.

## Result family

[`help.TimezonesList`](/reference/telegram/types/results/help-timezones-list/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`help.TimezonesList`](/reference/telegram/types/results/help-timezones-list/)
Known selected constructors: [`help.timezonesList`](/reference/telegram/types/help/timezones-list/), [`help.timezonesListNotModified`](/reference/telegram/types/help/timezones-list-not-modified/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
