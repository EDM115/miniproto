---
title: "CONTACT_ID_INVALID"
description: "The provided contact ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CONTACT_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided contact ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`contacts.acceptContact()`](/reference/telegram/functions/contacts/accept-contact/), [`contacts.addContact()`](/reference/telegram/functions/contacts/add-contact/), [`contacts.block()`](/reference/telegram/functions/contacts/block/), `contacts.deleteContact` (unavailable in this API snapshot), [`contacts.unblock()`](/reference/telegram/functions/contacts/unblock/), [`contacts.updateContactNote()`](/reference/telegram/functions/contacts/update-contact-note/)

## Python error class

```python
from miniproto.errors import ContactIdInvalid
```

Public access: `miniproto.errors.ContactIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
