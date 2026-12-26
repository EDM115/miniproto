---
title: "PRIVACY_KEY_INVALID"
description: "The privacy key is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PRIVACY_KEY_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The privacy key is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.getPrivacy()`](/reference/telegram/functions/account/get-privacy/), [`account.setPrivacy()`](/reference/telegram/functions/account/set-privacy/)

## Python error class

```python
from miniproto.errors import PrivacyKeyInvalid
```

Public access: `miniproto.errors.PrivacyKeyInvalid`.

[Schema sources](/reference/telegram/#provenance)
