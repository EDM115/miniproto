# messages.getEmojiKeywordsDifference()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-emoji-keywords-difference/

## Signature

```tl
messages.getEmojiKeywordsDifference#1508b6af lang_code:string from_version:int = EmojiKeywordsDifference;
```

## Result type

`EmojiKeywordsDifference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_code | string | — | — |  |
| from_version | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetEmojiKeywordsDifference
```

Public access: `miniproto.raw.functions.MessagesGetEmojiKeywordsDifference`.

## Result family

[`EmojiKeywordsDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/emoji-keywords-difference.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`EmojiKeywordsDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/emoji-keywords-difference.md)
Known selected constructors: [`emojiKeywordsDifference`](https://edm115.github.io/miniproto/reference/telegram/types/base/emoji-keywords-difference.md)

## Related methods

[`messages.getEmojiKeywords()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-emoji-keywords.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
