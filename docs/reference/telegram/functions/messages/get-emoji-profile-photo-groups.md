---
title: "messages.getEmojiProfilePhotoGroups"
description: "Telegram function messages.getEmojiProfilePhotoGroups() returning messages.EmojiGroups."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getEmojiProfilePhotoGroups"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x21a548f3"
---

## Signature

```tl
messages.getEmojiProfilePhotoGroups#21a548f3 hash:int = messages.EmojiGroups;
```

## Result type

`messages.EmojiGroups`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetEmojiProfilePhotoGroups
```

Public access: `miniproto.raw.functions.MessagesGetEmojiProfilePhotoGroups`.

## Result family

[`messages.EmojiGroups`](/reference/telegram/types/results/messages-emoji-groups/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.EmojiGroups`](/reference/telegram/types/results/messages-emoji-groups/)
Known selected constructors: [`messages.emojiGroups`](/reference/telegram/types/messages/emoji-groups/), [`messages.emojiGroupsNotModified`](/reference/telegram/types/messages/emoji-groups-not-modified/)

## Related methods

[`messages.getEmojiGroups()`](/reference/telegram/functions/messages/get-emoji-groups/), [`messages.getEmojiStatusGroups()`](/reference/telegram/functions/messages/get-emoji-status-groups/), [`messages.getEmojiStickerGroups()`](/reference/telegram/functions/messages/get-emoji-sticker-groups/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
