---
title: "messages.getEmojiKeywordsDifference"
description: "Telegram function messages.getEmojiKeywordsDifference() returning EmojiKeywordsDifference."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getEmojiKeywordsDifference"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1508b6af"
---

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

[`EmojiKeywordsDifference`](/reference/telegram/types/results/emoji-keywords-difference/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`EmojiKeywordsDifference`](/reference/telegram/types/results/emoji-keywords-difference/)
Known selected constructors: [`emojiKeywordsDifference`](/reference/telegram/types/base/emoji-keywords-difference/)

## Related methods

[`messages.getEmojiKeywords()`](/reference/telegram/functions/messages/get-emoji-keywords/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
