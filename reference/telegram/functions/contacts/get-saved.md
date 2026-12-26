# contacts.getSaved()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-saved/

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

[`SavedContact`](https://edm115.github.io/miniproto/reference/telegram/types/results/saved-contact.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`TAKEOUT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/takeout-invalid.md) | The specified takeout ID is invalid. |
| 400 | [`TAKEOUT_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/takeout-required.md) | A [takeout](https://core.telegram.org/api/takeout) session needs to be initialized first, [see here &raquo; for more info](https://core.telegram.org/api/takeout). |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`TAKEOUT_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/takeout-required-403.md) | A [takeout](https://core.telegram.org/api/takeout) session needs to be initialized first, [see here &raquo; for more info](https://core.telegram.org/api/takeout). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`SavedContact`](https://edm115.github.io/miniproto/reference/telegram/types/results/saved-contact.md)
Known selected constructors: [`savedPhoneContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/saved-phone-contact.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
