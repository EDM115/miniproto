---
title: "messages.getRecentStickers"
description: "Telegram function messages.getRecentStickers() returning messages.RecentStickers."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getRecentStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9da9403b"
---

## Signature

```tl
messages.getRecentStickers#9da9403b flags:# attached:flags.0?true hash:long = messages.RecentStickers;
```

## Result type

`messages.RecentStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| attached | flags.0?true | flags.0 | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| attached | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesGetRecentStickers
```

Public access: `miniproto.raw.functions.MessagesGetRecentStickers`.

## Result family

[`messages.RecentStickers`](/reference/telegram/types/results/messages-recent-stickers/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.RecentStickers`](/reference/telegram/types/results/messages-recent-stickers/)
Known selected constructors: [`messages.recentStickers`](/reference/telegram/types/messages/recent-stickers/), [`messages.recentStickersNotModified`](/reference/telegram/types/messages/recent-stickers-not-modified/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
