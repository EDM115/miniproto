---
title: "VIDEO_STOP_FORBIDDEN"
description: "You cannot stop the video stream."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:VIDEO_STOP_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You cannot stop the video stream.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.editGroupCallParticipant()`](/reference/telegram/functions/phone/edit-group-call-participant/)

## Python error class

```python
from miniproto.errors import VideoStopForbidden
```

Public access: `miniproto.errors.VideoStopForbidden`.

[Schema sources](/reference/telegram/#provenance)
