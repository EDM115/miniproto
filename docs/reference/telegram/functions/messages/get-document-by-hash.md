---
title: "messages.getDocumentByHash"
description: "Telegram function messages.getDocumentByHash() returning Document."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getDocumentByHash"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb1f2061f"
---

## Signature

```tl
messages.getDocumentByHash#b1f2061f sha256:bytes size:long mime_type:string = Document;
```

## Result type

`Document`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| sha256 | bytes | — | — |  |
| size | long | — | — |  |
| mime_type | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetDocumentByHash
```

Public access: `miniproto.raw.functions.MessagesGetDocumentByHash`.

## Result family

[`Document`](/reference/telegram/types/results/document/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`SHA256_HASH_INVALID`](/reference/telegram/errors/sha256-hash-invalid/) | The provided SHA256 hash is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`Document`](/reference/telegram/types/results/document/)
Known selected constructors: [`document`](/reference/telegram/types/base/document/), [`documentEmpty`](/reference/telegram/types/base/document-empty/)

## Related methods

[`account.uploadRingtone()`](/reference/telegram/functions/account/upload-ringtone/), [`account.uploadTheme()`](/reference/telegram/functions/account/upload-theme/), [`messages.getCustomEmojiDocuments()`](/reference/telegram/functions/messages/get-custom-emoji-documents/)

[Schema sources](/reference/telegram/#provenance)
