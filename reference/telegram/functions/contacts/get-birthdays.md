# contacts.getBirthdays()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-birthdays/

## Signature

```tl
contacts.getBirthdays#daeda864 = contacts.ContactBirthdays;
```

## Result type

`contacts.ContactBirthdays`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import ContactsGetBirthdays
```

Public access: `miniproto.raw.functions.ContactsGetBirthdays`.

## Result family

[`contacts.ContactBirthdays`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-contact-birthdays.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`contacts.ContactBirthdays`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-contact-birthdays.md)
Known selected constructors: [`contacts.contactBirthdays`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/contact-birthdays.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
