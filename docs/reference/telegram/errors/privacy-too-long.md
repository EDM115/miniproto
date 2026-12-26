---
title: "PRIVACY_TOO_LONG"
description: "Too many privacy rules were specified, the current limit is 1000."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PRIVACY_TOO_LONG"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Too many privacy rules were specified, the current limit is 1000.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.setPrivacy()`](/reference/telegram/functions/account/set-privacy/)

## Python error class

```python
from miniproto.errors import PrivacyTooLong
```

Public access: `miniproto.errors.PrivacyTooLong`.

[Schema sources](/reference/telegram/#provenance)
