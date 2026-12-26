# messages.getCustomEmojiDocuments()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-custom-emoji-documents/

## Signature

```tl
messages.getCustomEmojiDocuments#d9ab0f54 document_id:Vector<long> = Vector<Document>;
```

## Result type

`Vector<Document>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| document_id | Vector<long> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesGetCustomEmojiDocuments
```

Public access: `miniproto.raw.functions.MessagesGetCustomEmojiDocuments`.

## Result family

[`Document`](https://edm115.github.io/miniproto/reference/telegram/types/results/document.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`Document`](https://edm115.github.io/miniproto/reference/telegram/types/results/document.md)
Known selected constructors: [`document`](https://edm115.github.io/miniproto/reference/telegram/types/base/document.md), [`documentEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-empty.md)

## Related methods

[`account.uploadRingtone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-ringtone.md), [`account.uploadTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-theme.md), [`messages.getDocumentByHash()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-document-by-hash.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
