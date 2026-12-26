---
title: "messages.getMyStickers"
description: "Telegram function messages.getMyStickers() returning messages.MyStickers."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getMyStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd0b5e1fc"
---

## Signature

```tl
messages.getMyStickers#d0b5e1fc offset_id:long limit:int = messages.MyStickers;
```

## Result type

`messages.MyStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| offset_id | long | — | — |  |
| limit | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetMyStickers
```

Public access: `miniproto.raw.functions.MessagesGetMyStickers`.

## Result family

[`messages.MyStickers`](/reference/telegram/types/results/messages-my-stickers/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.MyStickers`](/reference/telegram/types/results/messages-my-stickers/)
Known selected constructors: [`messages.myStickers`](/reference/telegram/types/messages/my-stickers/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
