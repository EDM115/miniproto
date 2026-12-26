# messages.getDocumentByHash()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-document-by-hash/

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

[`Document`](https://edm115.github.io/miniproto/reference/telegram/types/results/document.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`SHA256_HASH_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/sha256-hash-invalid.md) | The provided SHA256 hash is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`Document`](https://edm115.github.io/miniproto/reference/telegram/types/results/document.md)
Known selected constructors: [`document`](https://edm115.github.io/miniproto/reference/telegram/types/base/document.md), [`documentEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/document-empty.md)

## Related methods

[`account.uploadRingtone()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-ringtone.md), [`account.uploadTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/upload-theme.md), [`messages.getCustomEmojiDocuments()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-custom-emoji-documents.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
