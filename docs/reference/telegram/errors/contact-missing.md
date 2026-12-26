---
title: "CONTACT_MISSING"
description: "The specified user is not a contact."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CONTACT_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified user is not a contact.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`contacts.updateContactNote()`](/reference/telegram/functions/contacts/update-contact-note/), [`photos.uploadContactProfilePhoto()`](/reference/telegram/functions/photos/upload-contact-profile-photo/)

## Python error class

```python
from miniproto.errors import ContactMissing
```

Public access: `miniproto.errors.ContactMissing`.

[Schema sources](/reference/telegram/#provenance)
