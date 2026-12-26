---
title: "messages.searchStickers"
description: "Telegram function messages.searchStickers() returning messages.FoundStickers."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.searchStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x29b1c66a"
---

## Signature

```tl
messages.searchStickers#29b1c66a flags:# emojis:flags.0?true q:string emoticon:string lang_code:Vector<string> offset:int limit:int hash:long = messages.FoundStickers;
```

## Result type

`messages.FoundStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| emojis | flags.0?true | flags.0 | — |  |
| q | string | — | — |  |
| emoticon | string | — | — |  |
| lang_code | Vector<string> | — | — |  |
| offset | int | — | — |  |
| limit | int | — | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| emojis | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesSearchStickers
```

Public access: `miniproto.raw.functions.MessagesSearchStickers`.

## Result family

[`messages.FoundStickers`](/reference/telegram/types/results/messages-found-stickers/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.FoundStickers`](/reference/telegram/types/results/messages-found-stickers/)
Known selected constructors: [`messages.foundStickers`](/reference/telegram/types/messages/found-stickers/), [`messages.foundStickersNotModified`](/reference/telegram/types/messages/found-stickers-not-modified/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
