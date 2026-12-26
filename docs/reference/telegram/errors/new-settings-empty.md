---
title: "NEW_SETTINGS_EMPTY"
description: "No password is set on the current account, and no new password was specified in `new_settings`."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:NEW_SETTINGS_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

No password is set on the current account, and no new password was specified in `new_settings`.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/)

## Python error class

```python
from miniproto.errors import NewSettingsEmpty
```

Public access: `miniproto.errors.NewSettingsEmpty`.

[Schema sources](/reference/telegram/#provenance)
