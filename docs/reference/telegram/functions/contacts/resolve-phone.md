---
title: "contacts.resolvePhone"
description: "Telegram function contacts.resolvePhone() returning contacts.ResolvedPeer."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "contacts.resolvePhone"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8af94344"
---

## Signature

```tl
contacts.resolvePhone#8af94344 phone:string = contacts.ResolvedPeer;
```

## Result type

`contacts.ResolvedPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import ContactsResolvePhone
```

Public access: `miniproto.raw.functions.ContactsResolvePhone`.

## Result family

[`contacts.ResolvedPeer`](/reference/telegram/types/results/contacts-resolved-peer/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PHONE_NOT_OCCUPIED`](/reference/telegram/errors/phone-not-occupied/) | No user is associated to the specified phone number. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`contacts.ResolvedPeer`](/reference/telegram/types/results/contacts-resolved-peer/)
Known selected constructors: [`contacts.resolvedPeer`](/reference/telegram/types/contacts/resolved-peer/)

## Related methods

[`contacts.resolveUsername()`](/reference/telegram/functions/contacts/resolve-username/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
