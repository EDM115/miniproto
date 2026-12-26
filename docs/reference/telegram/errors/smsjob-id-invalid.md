---
title: "SMSJOB_ID_INVALID"
description: "The specified job ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SMSJOB_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified job ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`smsjobs.finishJob()`](/reference/telegram/functions/smsjobs/finish-job/), [`smsjobs.getSmsJob()`](/reference/telegram/functions/smsjobs/get-sms-job/)

## Python error class

```python
from miniproto.errors import SmsjobIdInvalid
```

Public access: `miniproto.errors.SmsjobIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
