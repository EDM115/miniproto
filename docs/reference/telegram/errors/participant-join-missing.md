---
title: "PARTICIPANT_JOIN_MISSING"
description: "Trying to enable a presentation, when the user hasn't joined the Video Chat with [phone.joinGroupCall](https://core.telegram.org/method/phone.joinGroupCall)."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PARTICIPANT_JOIN_MISSING"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

Trying to enable a presentation, when the user hasn't joined the Video Chat with [phone.joinGroupCall](https://core.telegram.org/method/phone.joinGroupCall).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.editGroupCallParticipant()`](/reference/telegram/functions/phone/edit-group-call-participant/), [`phone.joinGroupCallPresentation()`](/reference/telegram/functions/phone/join-group-call-presentation/)

## Python error class

```python
from miniproto.errors import ParticipantJoinMissing
```

Public access: `miniproto.errors.ParticipantJoinMissing`.

[Schema sources](/reference/telegram/#provenance)
