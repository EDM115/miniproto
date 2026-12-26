---
title: "USER_CHANNELS_TOO_MUCH"
description: "One of the users you tried to add is already in too many channels/supergroups."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:USER_CHANNELS_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

One of the users you tried to add is already in too many channels/supergroups.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), `channels.editCreator` (unavailable in this API snapshot), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`messages.hideChatJoinRequest()`](/reference/telegram/functions/messages/hide-chat-join-request/)

## Python error class

```python
from miniproto.errors import UserChannelsTooMuch403
```

Public access: `miniproto.errors.UserChannelsTooMuch403`.

[Schema sources](/reference/telegram/#provenance)
