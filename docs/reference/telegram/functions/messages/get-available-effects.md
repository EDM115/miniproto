---
title: "messages.getAvailableEffects"
description: "Telegram function messages.getAvailableEffects() returning messages.AvailableEffects."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getAvailableEffects"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdea20a39"
---

## Signature

```tl
messages.getAvailableEffects#dea20a39 hash:int = messages.AvailableEffects;
```

## Result type

`messages.AvailableEffects`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetAvailableEffects
```

Public access: `miniproto.raw.functions.MessagesGetAvailableEffects`.

## Result family

[`messages.AvailableEffects`](/reference/telegram/types/results/messages-available-effects/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.AvailableEffects`](/reference/telegram/types/results/messages-available-effects/)
Known selected constructors: [`messages.availableEffects`](/reference/telegram/types/messages/available-effects/), [`messages.availableEffectsNotModified`](/reference/telegram/types/messages/available-effects-not-modified/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
