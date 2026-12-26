---
title: "PARTICIPANT_VERSION_OUTDATED"
description: "The other participant does not use an up to date telegram client with support for calls."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PARTICIPANT_VERSION_OUTDATED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The other participant does not use an up to date telegram client with support for calls.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.requestCall()`](/reference/telegram/functions/phone/request-call/)

## Python error class

```python
from miniproto.errors import ParticipantVersionOutdated
```

Public access: `miniproto.errors.ParticipantVersionOutdated`.

[Schema sources](/reference/telegram/#provenance)
