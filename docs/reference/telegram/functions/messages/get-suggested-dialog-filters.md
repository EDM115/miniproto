---
title: "messages.getSuggestedDialogFilters"
description: "Telegram function messages.getSuggestedDialogFilters() returning Vector<DialogFilterSuggested>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.getSuggestedDialogFilters"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa29cd42c"
---

## Signature

```tl
messages.getSuggestedDialogFilters#a29cd42c = Vector<DialogFilterSuggested>;
```

## Result type

`Vector<DialogFilterSuggested>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import MessagesGetSuggestedDialogFilters
```

Public access: `miniproto.raw.functions.MessagesGetSuggestedDialogFilters`.

## Result family

[`DialogFilterSuggested`](/reference/telegram/types/results/dialog-filter-suggested/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`DialogFilterSuggested`](/reference/telegram/types/results/dialog-filter-suggested/)
Known selected constructors: [`dialogFilterSuggested`](/reference/telegram/types/base/dialog-filter-suggested/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
