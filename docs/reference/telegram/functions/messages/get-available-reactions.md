---
title: "messages.getAvailableReactions"
description: "Telegram function messages.getAvailableReactions() returning messages.AvailableReactions."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getAvailableReactions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x18dea0ac"
---

## Signature

```tl
messages.getAvailableReactions#18dea0ac hash:int = messages.AvailableReactions;
```

## Result type

`messages.AvailableReactions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetAvailableReactions
```

Public access: `miniproto.raw.functions.MessagesGetAvailableReactions`.

## Result family

[`messages.AvailableReactions`](/reference/telegram/types/results/messages-available-reactions/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.AvailableReactions`](/reference/telegram/types/results/messages-available-reactions/)
Known selected constructors: [`messages.availableReactions`](/reference/telegram/types/messages/available-reactions/), [`messages.availableReactionsNotModified`](/reference/telegram/types/messages/available-reactions-not-modified/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
