---
title: "messages.getEmojiStickers"
description: "Telegram function messages.getEmojiStickers() returning messages.AllStickers."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getEmojiStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xfbfca18f"
---

## Signature

```tl
messages.getEmojiStickers#fbfca18f hash:long = messages.AllStickers;
```

## Result type

`messages.AllStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetEmojiStickers
```

Public access: `miniproto.raw.functions.MessagesGetEmojiStickers`.

## Result family

[`messages.AllStickers`](/reference/telegram/types/results/messages-all-stickers/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.AllStickers`](/reference/telegram/types/results/messages-all-stickers/)
Known selected constructors: [`messages.allStickers`](/reference/telegram/types/messages/all-stickers/), [`messages.allStickersNotModified`](/reference/telegram/types/messages/all-stickers-not-modified/)

## Related methods

[`messages.getAllStickers()`](/reference/telegram/functions/messages/get-all-stickers/), [`messages.getMaskStickers()`](/reference/telegram/functions/messages/get-mask-stickers/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
