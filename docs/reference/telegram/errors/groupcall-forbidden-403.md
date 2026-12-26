---
title: "GROUPCALL_FORBIDDEN"
description: "The specified group call cannot be used in this context."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:GROUPCALL_FORBIDDEN"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified group call cannot be used in this context.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`messages.setTyping()`](/reference/telegram/functions/messages/set-typing/), [`phone.discardGroupCall()`](/reference/telegram/functions/phone/discard-group-call/), [`phone.editGroupCallParticipant()`](/reference/telegram/functions/phone/edit-group-call-participant/), [`phone.editGroupCallTitle()`](/reference/telegram/functions/phone/edit-group-call-title/), [`phone.getGroupCall()`](/reference/telegram/functions/phone/get-group-call/), [`phone.inviteToGroupCall()`](/reference/telegram/functions/phone/invite-to-group-call/), [`phone.joinGroupCall()`](/reference/telegram/functions/phone/join-group-call/), [`phone.toggleGroupCallRecord()`](/reference/telegram/functions/phone/toggle-group-call-record/), [`phone.toggleGroupCallSettings()`](/reference/telegram/functions/phone/toggle-group-call-settings/), [`phone.toggleGroupCallStartSubscription()`](/reference/telegram/functions/phone/toggle-group-call-start-subscription/)

## Python error class

```python
from miniproto.errors import GroupcallForbidden403
```

Public access: `miniproto.errors.GroupcallForbidden403`.

[Schema sources](/reference/telegram/#provenance)
