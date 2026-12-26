---
title: "messages.getOldFeaturedStickers"
description: "Telegram function messages.getOldFeaturedStickers() returning messages.FeaturedStickers."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getOldFeaturedStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7ed094a1"
---

## Signature

```tl
messages.getOldFeaturedStickers#7ed094a1 offset:int limit:int hash:long = messages.FeaturedStickers;
```

## Result type

`messages.FeaturedStickers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| offset | int | — | — |  |
| limit | int | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetOldFeaturedStickers
```

Public access: `miniproto.raw.functions.MessagesGetOldFeaturedStickers`.

## Result family

[`messages.FeaturedStickers`](/reference/telegram/types/results/messages-featured-stickers/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.FeaturedStickers`](/reference/telegram/types/results/messages-featured-stickers/)
Known selected constructors: [`messages.featuredStickers`](/reference/telegram/types/messages/featured-stickers/), [`messages.featuredStickersNotModified`](/reference/telegram/types/messages/featured-stickers-not-modified/)

## Related methods

[`messages.getFeaturedEmojiStickers()`](/reference/telegram/functions/messages/get-featured-emoji-stickers/), [`messages.getFeaturedStickers()`](/reference/telegram/functions/messages/get-featured-stickers/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
