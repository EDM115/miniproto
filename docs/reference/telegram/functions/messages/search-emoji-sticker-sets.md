---
title: "messages.searchEmojiStickerSets"
description: "Telegram function messages.searchEmojiStickerSets() returning messages.FoundStickerSets."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.searchEmojiStickerSets"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x92b4494c"
---

## Signature

```tl
messages.searchEmojiStickerSets#92b4494c flags:# exclude_featured:flags.0?true q:string hash:long = messages.FoundStickerSets;
```

## Result type

`messages.FoundStickerSets`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| exclude_featured | flags.0?true | flags.0 | — |  |
| q | string | — | — |  |
| hash | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| exclude_featured | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import MessagesSearchEmojiStickerSets
```

Public access: `miniproto.raw.functions.MessagesSearchEmojiStickerSets`.

## Result family

[`messages.FoundStickerSets`](/reference/telegram/types/results/messages-found-sticker-sets/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.FoundStickerSets`](/reference/telegram/types/results/messages-found-sticker-sets/)
Known selected constructors: [`messages.foundStickerSets`](/reference/telegram/types/messages/found-sticker-sets/), [`messages.foundStickerSetsNotModified`](/reference/telegram/types/messages/found-sticker-sets-not-modified/)

## Related methods

[`messages.searchStickerSets()`](/reference/telegram/functions/messages/search-sticker-sets/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
