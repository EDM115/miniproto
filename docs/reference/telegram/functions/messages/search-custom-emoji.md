---
title: "messages.searchCustomEmoji"
description: "Telegram function messages.searchCustomEmoji() returning EmojiList."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.searchCustomEmoji"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2c11c0d7"
---

## Signature

```tl
messages.searchCustomEmoji#2c11c0d7 emoticon:string hash:long = EmojiList;
```

## Result type

`EmojiList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| emoticon | string | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesSearchCustomEmoji
```

Public access: `miniproto.raw.functions.MessagesSearchCustomEmoji`.

## Result family

[`EmojiList`](/reference/telegram/types/results/emoji-list/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`EMOTICON_EMPTY`](/reference/telegram/errors/emoticon-empty/) | The emoji is empty. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`EmojiList`](/reference/telegram/types/results/emoji-list/)
Known selected constructors: [`emojiList`](/reference/telegram/types/base/emoji-list/), [`emojiListNotModified`](/reference/telegram/types/base/emoji-list-not-modified/)

## Related methods

[`account.getChannelRestrictedStatusEmojis()`](/reference/telegram/functions/account/get-channel-restricted-status-emojis/), [`account.getDefaultBackgroundEmojis()`](/reference/telegram/functions/account/get-default-background-emojis/), [`account.getDefaultGroupPhotoEmojis()`](/reference/telegram/functions/account/get-default-group-photo-emojis/), [`account.getDefaultProfilePhotoEmojis()`](/reference/telegram/functions/account/get-default-profile-photo-emojis/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
