---
title: "messages.getFavedStickers"
description: "Telegram function messages.getFavedStickers() returning messages.FavedStickers."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getFavedStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x04f1aaa9"
---

## Signature

```tl
messages.getFavedStickers#04f1aaa9 hash:long = messages.FavedStickers;
```

## Result type

`messages.FavedStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetFavedStickers
```

Public access: `miniproto.raw.functions.MessagesGetFavedStickers`.

## Result family

[`messages.FavedStickers`](/reference/telegram/types/results/messages-faved-stickers/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.FavedStickers`](/reference/telegram/types/results/messages-faved-stickers/)
Known selected constructors: [`messages.favedStickers`](/reference/telegram/types/messages/faved-stickers/), [`messages.favedStickersNotModified`](/reference/telegram/types/messages/faved-stickers-not-modified/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
