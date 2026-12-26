---
title: "USERPIC_PRIVACY_REQUIRED"
description: "You need to disable privacy settings for your profile picture in order to make your geolocation public."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "406:USERPIC_PRIVACY_REQUIRED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You need to disable privacy settings for your profile picture in order to make your geolocation public.

## Error details

- code: 406
- parameterized: no
- mapped methods: [`contacts.getLocated()`](/reference/telegram/functions/contacts/get-located/)

## Python error class

```python
from miniproto.errors import UserpicPrivacyRequired
```

Public access: `miniproto.errors.UserpicPrivacyRequired`.

[Schema sources](/reference/telegram/#provenance)
