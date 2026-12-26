---
title: "INVITE_FORBIDDEN_WITH_JOINAS"
description: "If the user has anonymously joined a group call as a channel, they can't invite other users to the group call because that would cause deanonymization, because the invite would be sent using the original user ID, not the anonymized channel ID."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:INVITE_FORBIDDEN_WITH_JOINAS"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

If the user has anonymously joined a group call as a channel, they can't invite other users to the group call because that would cause deanonymization, because the invite would be sent using the original user ID, not the anonymized channel ID.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`phone.inviteToGroupCall()`](/reference/telegram/functions/phone/invite-to-group-call/)

## Python error class

```python
from miniproto.errors import InviteForbiddenWithJoinas
```

Public access: `miniproto.errors.InviteForbiddenWithJoinas`.

[Schema sources](/reference/telegram/#provenance)
