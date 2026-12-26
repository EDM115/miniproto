---
title: "messages.getPinnedSavedDialogs"
description: "Telegram function messages.getPinnedSavedDialogs() returning messages.SavedDialogs."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getPinnedSavedDialogs"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd63d94e0"
---

## Signature

```tl
messages.getPinnedSavedDialogs#d63d94e0 = messages.SavedDialogs;
```

## Result type

`messages.SavedDialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import MessagesGetPinnedSavedDialogs
```

Public access: `miniproto.raw.functions.MessagesGetPinnedSavedDialogs`.

## Result family

[`messages.SavedDialogs`](/reference/telegram/types/results/messages-saved-dialogs/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.SavedDialogs`](/reference/telegram/types/results/messages-saved-dialogs/)
Known selected constructors: [`messages.savedDialogs`](/reference/telegram/types/messages/saved-dialogs/), [`messages.savedDialogsNotModified`](/reference/telegram/types/messages/saved-dialogs-not-modified/), [`messages.savedDialogsSlice`](/reference/telegram/types/messages/saved-dialogs-slice/)

## Related methods

[`messages.getSavedDialogs()`](/reference/telegram/functions/messages/get-saved-dialogs/), [`messages.getSavedDialogsByID()`](/reference/telegram/functions/messages/get-saved-dialogs-by-id/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
