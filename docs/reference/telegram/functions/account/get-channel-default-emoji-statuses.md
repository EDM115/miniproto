---
title: "account.getChannelDefaultEmojiStatuses"
description: "Telegram function account.getChannelDefaultEmojiStatuses() returning account.EmojiStatuses."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getChannelDefaultEmojiStatuses"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7727a7d5"
---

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

[`account.EmojiStatuses`](/reference/telegram/types/results/account-emoji-statuses/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.EmojiStatuses`](/reference/telegram/types/results/account-emoji-statuses/)
Known selected constructors: [`account.emojiStatuses`](/reference/telegram/types/account/emoji-statuses/), [`account.emojiStatusesNotModified`](/reference/telegram/types/account/emoji-statuses-not-modified/)

## Related methods

[`account.getCollectibleEmojiStatuses()`](/reference/telegram/functions/account/get-collectible-emoji-statuses/), [`account.getDefaultEmojiStatuses()`](/reference/telegram/functions/account/get-default-emoji-statuses/), [`account.getRecentEmojiStatuses()`](/reference/telegram/functions/account/get-recent-emoji-statuses/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
