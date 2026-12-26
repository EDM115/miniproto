---
title: "messages.getPinnedDialogs"
description: "Telegram function messages.getPinnedDialogs() returning messages.PeerDialogs."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getPinnedDialogs"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd6b94df2"
---

## Signature

```tl
messages.getPinnedDialogs#d6b94df2 folder_id:int = messages.PeerDialogs;
```

## Result type

`messages.PeerDialogs`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| folder_id | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetPinnedDialogs
```

Public access: `miniproto.raw.functions.MessagesGetPinnedDialogs`.

## Result family

[`messages.PeerDialogs`](/reference/telegram/types/results/messages-peer-dialogs/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FOLDER_ID_INVALID`](/reference/telegram/errors/folder-id-invalid/) | Invalid folder ID. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.PeerDialogs`](/reference/telegram/types/results/messages-peer-dialogs/)
Known selected constructors: [`messages.peerDialogs`](/reference/telegram/types/messages/peer-dialogs/)

## Related methods

[`messages.getPeerDialogs()`](/reference/telegram/functions/messages/get-peer-dialogs/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
