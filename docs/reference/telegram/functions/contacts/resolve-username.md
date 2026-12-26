---
title: "contacts.resolveUsername"
description: "Telegram function contacts.resolveUsername() returning contacts.ResolvedPeer."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "contacts.resolveUsername"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0x725afbbc"
---

## Signature

```tl
contacts.resolveUsername#725afbbc flags:# username:string referer:flags.0?string = contacts.ResolvedPeer;
```

## Result type

`contacts.ResolvedPeer`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| username | string | — | — |  |
| referer | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| referer | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import ContactsResolveUsername
```

Public access: `miniproto.raw.functions.ContactsResolveUsername`.

## Result family

[`contacts.ResolvedPeer`](/reference/telegram/types/results/contacts-resolved-peer/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CONNECTION_LAYER_INVALID`](/reference/telegram/errors/connection-layer-invalid/) | Layer invalid. |
| 400 | [`STARREF_EXPIRED`](/reference/telegram/errors/starref-expired/) | The specified referral link is invalid. |
| 400 | [`USERNAME_INVALID`](/reference/telegram/errors/username-invalid/) | The provided username is not valid. |
| 400 | [`USERNAME_NOT_OCCUPIED`](/reference/telegram/errors/username-not-occupied/) | The provided username is not occupied. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`contacts.ResolvedPeer`](/reference/telegram/types/results/contacts-resolved-peer/)
Known selected constructors: [`contacts.resolvedPeer`](/reference/telegram/types/contacts/resolved-peer/)

## Related methods

[`contacts.resolvePhone()`](/reference/telegram/functions/contacts/resolve-phone/)

[Schema sources](/reference/telegram/#provenance)
