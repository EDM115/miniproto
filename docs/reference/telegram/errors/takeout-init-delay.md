---
title: "TAKEOUT_INIT_DELAY_%d"
description: "Sorry, for security reasons, you will be able to begin downloading your data in %d seconds. We have notified all your devices about the export request to make sure it's authorized and to give you time to react if it's not."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "420:TAKEOUT_INIT_DELAY_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Sorry, for security reasons, you will be able to begin downloading your data in %d seconds. We have notified all your devices about the export request to make sure it's authorized and to give you time to react if it's not.

## Error details

- code: 420
- parameterized: yes
- mapped methods: [`account.initTakeoutSession()`](/reference/telegram/functions/account/init-takeout-session/)

## Python error class

```python
from miniproto.errors import TakeoutInitDelay
```

Public access: `miniproto.errors.TakeoutInitDelay`.

[Schema sources](/reference/telegram/#provenance)
