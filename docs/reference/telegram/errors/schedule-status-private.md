---
title: "SCHEDULE_STATUS_PRIVATE"
description: "Can't schedule until user is online, if the user's last seen timestamp is hidden by their privacy settings."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:SCHEDULE_STATUS_PRIVATE"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Can't schedule until user is online, if the user's last seen timestamp is hidden by their privacy settings.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/)

## Python error class

```python
from miniproto.errors import ScheduleStatusPrivate
```

Public access: `miniproto.errors.ScheduleStatusPrivate`.

[Schema sources](/reference/telegram/#provenance)
