---
title: "AUTOARCHIVE_NOT_AVAILABLE"
description: "The autoarchive setting is not available at this time: please check the value of the [autoarchive_setting_available field in client config &raquo;](https://core.telegram.org/api/config#client-configuration) before calling this method."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:AUTOARCHIVE_NOT_AVAILABLE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The autoarchive setting is not available at this time: please check the value of the [autoarchive_setting_available field in client config &raquo;](https://core.telegram.org/api/config#client-configuration) before calling this method.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.setGlobalPrivacySettings()`](/reference/telegram/functions/account/set-global-privacy-settings/)

## Python error class

```python
from miniproto.errors import AutoarchiveNotAvailable
```

Public access: `miniproto.errors.AutoarchiveNotAvailable`.

[Schema sources](/reference/telegram/#provenance)
