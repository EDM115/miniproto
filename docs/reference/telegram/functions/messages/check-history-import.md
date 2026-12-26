---
title: "messages.checkHistoryImport"
description: "Telegram function messages.checkHistoryImport() returning messages.HistoryImportParsed."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.checkHistoryImport"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x43fe19f3"
---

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

[`messages.HistoryImportParsed`](/reference/telegram/types/results/messages-history-import-parsed/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`IMPORT_FORMAT_UNRECOGNIZED`](/reference/telegram/errors/import-format-unrecognized/) | The specified chat export file was exported from an unsupported chat app. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.HistoryImportParsed`](/reference/telegram/types/results/messages-history-import-parsed/)
Known selected constructors: [`messages.historyImportParsed`](/reference/telegram/types/messages/history-import-parsed/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
