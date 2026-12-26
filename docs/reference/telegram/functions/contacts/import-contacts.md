---
title: "contacts.importContacts"
description: "Telegram function contacts.importContacts() returning contacts.ImportedContacts."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "contacts.importContacts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2c800be5"
---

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

[`contacts.ImportedContacts`](/reference/telegram/types/results/contacts-imported-contacts/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputContact`](/reference/telegram/types/results/input-contact/)
Known selected constructors: [`inputPhoneContact`](/reference/telegram/types/base/input-phone-contact/)

## Returned types

[`contacts.ImportedContacts`](/reference/telegram/types/results/contacts-imported-contacts/)
Known selected constructors: [`contacts.importedContacts`](/reference/telegram/types/contacts/imported-contacts/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
