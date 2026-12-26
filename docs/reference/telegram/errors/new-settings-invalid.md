---
title: "NEW_SETTINGS_INVALID"
description: "The new password settings are invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:NEW_SETTINGS_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The new password settings are invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updatePasswordSettings()`](/reference/telegram/functions/account/update-password-settings/), [`auth.recoverPassword()`](/reference/telegram/functions/auth/recover-password/)

## Python error class

```python
from miniproto.errors import NewSettingsInvalid
```

Public access: `miniproto.errors.NewSettingsInvalid`.

[Schema sources](/reference/telegram/#provenance)
