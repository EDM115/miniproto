---
title: "messages.getEmojiKeywordsLanguages"
description: "Telegram function messages.getEmojiKeywordsLanguages() returning Vector<EmojiLanguage>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getEmojiKeywordsLanguages"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4e9963b2"
---

## Signature

```tl
messages.getEmojiKeywordsLanguages#4e9963b2 lang_codes:Vector<string> = Vector<EmojiLanguage>;
```

## Result type

`Vector<EmojiLanguage>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_codes | Vector<string> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetEmojiKeywordsLanguages
```

Public access: `miniproto.raw.functions.MessagesGetEmojiKeywordsLanguages`.

## Result family

[`EmojiLanguage`](/reference/telegram/types/results/emoji-language/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`EmojiLanguage`](/reference/telegram/types/results/emoji-language/)
Known selected constructors: [`emojiLanguage`](/reference/telegram/types/base/emoji-language/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
