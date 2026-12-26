# contacts.importContacts()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/contacts/import-contacts/

## Signature

```tl
contacts.importContacts#2c800be5 contacts:Vector<InputContact> = contacts.ImportedContacts;
```

## Result type

`contacts.ImportedContacts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| contacts | Vector<InputContact> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import ContactsImportContacts
```

Public access: `miniproto.raw.functions.ContactsImportContacts`.

## Result family

[`contacts.ImportedContacts`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-imported-contacts.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputContact`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-contact.md)
Known selected constructors: [`inputPhoneContact`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-phone-contact.md)

## Returned types

[`contacts.ImportedContacts`](https://edm115.github.io/miniproto/reference/telegram/types/results/contacts-imported-contacts.md)
Known selected constructors: [`contacts.importedContacts`](https://edm115.github.io/miniproto/reference/telegram/types/contacts/imported-contacts.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
