---
title: "messages.getStickers"
description: "Telegram function messages.getStickers() returning messages.Stickers."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd5a5d3a1"
---

## Signature

```tl
messages.getStickers#d5a5d3a1 emoticon:string hash:long = messages.Stickers;
```

## Result type

`messages.Stickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| emoticon | string | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetStickers
```

Public access: `miniproto.raw.functions.MessagesGetStickers`.

## Result family

[`messages.Stickers`](/reference/telegram/types/results/messages-stickers/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`EMOTICON_EMPTY`](/reference/telegram/errors/emoticon-empty/) | The emoji is empty. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.Stickers`](/reference/telegram/types/results/messages-stickers/)
Known selected constructors: [`messages.stickers`](/reference/telegram/types/messages/stickers/), [`messages.stickersNotModified`](/reference/telegram/types/messages/stickers-not-modified/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
