---
title: "contacts.getContactIDs"
description: "Telegram function contacts.getContactIDs() returning Vector<int>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "contacts.getContactIDs"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7adc669d"
---

## Signature

```tl
contacts.getContactIDs#7adc669d hash:long = Vector<int>;
```

## Result type

`Vector<int>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import ContactsGetContactIDs
```

Public access: `miniproto.raw.functions.ContactsGetContactIDs`.

## Result family

`Vector<int>` (no selected constructor result-family page)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

No non-primitive type relationships were found.


## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
