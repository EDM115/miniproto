---
title: "messages.getDialogFilters"
description: "Telegram function messages.getDialogFilters() returning messages.DialogFilters."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getDialogFilters"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xefd48c89"
---

## Signature

```tl
messages.getDialogFilters#efd48c89 = messages.DialogFilters;
```

## Result type

`messages.DialogFilters`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import MessagesGetDialogFilters
```

Public access: `miniproto.raw.functions.MessagesGetDialogFilters`.

## Result family

[`messages.DialogFilters`](/reference/telegram/types/results/messages-dialog-filters/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.DialogFilters`](/reference/telegram/types/results/messages-dialog-filters/)
Known selected constructors: [`messages.dialogFilters`](/reference/telegram/types/messages/dialog-filters/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
