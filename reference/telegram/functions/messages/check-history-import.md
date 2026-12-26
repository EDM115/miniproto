# messages.checkHistoryImport()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/check-history-import/

## Signature

```tl
messages.checkHistoryImport#43fe19f3 import_head:string = messages.HistoryImportParsed;
```

## Result type

`messages.HistoryImportParsed`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| import_head | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesCheckHistoryImport
```

Public access: `miniproto.raw.functions.MessagesCheckHistoryImport`.

## Result family

[`messages.HistoryImportParsed`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-history-import-parsed.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`IMPORT_FORMAT_UNRECOGNIZED`](https://edm115.github.io/miniproto/reference/telegram/errors/import-format-unrecognized.md) | The specified chat export file was exported from an unsupported chat app. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.HistoryImportParsed`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-history-import-parsed.md)
Known selected constructors: [`messages.historyImportParsed`](https://edm115.github.io/miniproto/reference/telegram/types/messages/history-import-parsed.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
