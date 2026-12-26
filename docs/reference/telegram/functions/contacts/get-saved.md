---
title: "contacts.getSaved"
description: "Telegram function contacts.getSaved() returning Vector<SavedContact>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "contacts.getSaved"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0x82f1e39f"
---

## Signature

```tl
contacts.getSaved#82f1e39f = Vector<SavedContact>;
```

## Result type

`Vector<SavedContact>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import ContactsGetSaved
```

Public access: `miniproto.raw.functions.ContactsGetSaved`.

## Result family

[`SavedContact`](/reference/telegram/types/results/saved-contact/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`TAKEOUT_INVALID`](/reference/telegram/errors/takeout-invalid/) | The specified takeout ID is invalid. |
| 400 | [`TAKEOUT_REQUIRED`](/reference/telegram/errors/takeout-required/) | A [takeout](https://core.telegram.org/api/takeout) session needs to be initialized first, [see here &raquo; for more info](https://core.telegram.org/api/takeout). |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`TAKEOUT_REQUIRED`](/reference/telegram/errors/takeout-required-403/) | A [takeout](https://core.telegram.org/api/takeout) session needs to be initialized first, [see here &raquo; for more info](https://core.telegram.org/api/takeout). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`SavedContact`](/reference/telegram/types/results/saved-contact/)
Known selected constructors: [`savedPhoneContact`](/reference/telegram/types/base/saved-phone-contact/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
