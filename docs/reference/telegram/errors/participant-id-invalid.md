---
title: "PARTICIPANT_ID_INVALID"
description: "The specified participant ID is invalid."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PARTICIPANT_ID_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified participant ID is invalid.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.deleteParticipantHistory()`](/reference/telegram/functions/channels/delete-participant-history/), [`channels.editBanned()`](/reference/telegram/functions/channels/edit-banned/), [`channels.getParticipant()`](/reference/telegram/functions/channels/get-participant/)

## Python error class

```python
from miniproto.errors import ParticipantIdInvalid
```

Public access: `miniproto.errors.ParticipantIdInvalid`.

[Schema sources](/reference/telegram/#provenance)
