---
title: "messages.getArchivedStickers"
description: "Telegram function messages.getArchivedStickers() returning messages.ArchivedStickers."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getArchivedStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x57f17692"
---

## Signature

```tl
messages.getArchivedStickers#57f17692 flags:# masks:flags.0?true emojis:flags.1?true offset_id:long limit:int = messages.ArchivedStickers;
```

## Result type

`messages.ArchivedStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| masks | flags.0?true | flags.0 | — |  |
| emojis | flags.1?true | flags.1 | — |  |
| offset_id | long | — | — |  |
| limit | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| masks | 0 | Controlled by `flags`; present when this bit is set. |
| emojis | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesGetArchivedStickers
```

Public access: `miniproto.raw.functions.MessagesGetArchivedStickers`.

## Result family

[`messages.ArchivedStickers`](/reference/telegram/types/results/messages-archived-stickers/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.ArchivedStickers`](/reference/telegram/types/results/messages-archived-stickers/)
Known selected constructors: [`messages.archivedStickers`](/reference/telegram/types/messages/archived-stickers/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
