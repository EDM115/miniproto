---
title: "bots.getPopularAppBots"
description: "Telegram function bots.getPopularAppBots() returning bots.PopularAppBots."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "bots.getPopularAppBots"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "bots"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc2510192"
---

## Signature

```tl
bots.getPopularAppBots#c2510192 offset:string limit:int = bots.PopularAppBots;
```

## Result type

`bots.PopularAppBots`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| offset | string | — | — |  |
| limit | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import BotsGetPopularAppBots
```

Public access: `miniproto.raw.functions.BotsGetPopularAppBots`.

## Result family

[`bots.PopularAppBots`](/reference/telegram/types/results/bots-popular-app-bots/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`bots.PopularAppBots`](/reference/telegram/types/results/bots-popular-app-bots/)
Known selected constructors: [`bots.popularAppBots`](/reference/telegram/types/bots/popular-app-bots/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
