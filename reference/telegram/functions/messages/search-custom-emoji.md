# messages.searchCustomEmoji()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/search-custom-emoji/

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

[`EmojiList`](https://edm115.github.io/miniproto/reference/telegram/types/results/emoji-list.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`EMOTICON_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/emoticon-empty.md) | The emoji is empty. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`EmojiList`](https://edm115.github.io/miniproto/reference/telegram/types/results/emoji-list.md)
Known selected constructors: [`emojiList`](https://edm115.github.io/miniproto/reference/telegram/types/base/emoji-list.md), [`emojiListNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/base/emoji-list-not-modified.md)

## Related methods

[`account.getChannelRestrictedStatusEmojis()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-channel-restricted-status-emojis.md), [`account.getDefaultBackgroundEmojis()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-default-background-emojis.md), [`account.getDefaultGroupPhotoEmojis()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-default-group-photo-emojis.md), [`account.getDefaultProfilePhotoEmojis()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-default-profile-photo-emojis.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
