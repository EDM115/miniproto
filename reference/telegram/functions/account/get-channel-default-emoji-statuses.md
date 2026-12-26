# account.getChannelDefaultEmojiStatuses()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-channel-default-emoji-statuses/

## Signature

```tl
account.getChannelDefaultEmojiStatuses#7727a7d5 hash:long = account.EmojiStatuses;
```

## Result type

`account.EmojiStatuses`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetChannelDefaultEmojiStatuses
```

Public access: `miniproto.raw.functions.AccountGetChannelDefaultEmojiStatuses`.

## Result family

[`account.EmojiStatuses`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-emoji-statuses.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.EmojiStatuses`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-emoji-statuses.md)
Known selected constructors: [`account.emojiStatuses`](https://edm115.github.io/miniproto/reference/telegram/types/account/emoji-statuses.md), [`account.emojiStatusesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/account/emoji-statuses-not-modified.md)

## Related methods

[`account.getCollectibleEmojiStatuses()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-collectible-emoji-statuses.md), [`account.getDefaultEmojiStatuses()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-default-emoji-statuses.md), [`account.getRecentEmojiStatuses()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-recent-emoji-statuses.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
