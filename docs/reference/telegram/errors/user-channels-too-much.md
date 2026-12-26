---
title: "USER_CHANNELS_TOO_MUCH"
description: "One of the users you tried to add is already in too many channels/supergroups."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_CHANNELS_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

One of the users you tried to add is already in too many channels/supergroups.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`messages.hideAllChatJoinRequests()`](/reference/telegram/functions/messages/hide-all-chat-join-requests/), [`messages.hideChatJoinRequest()`](/reference/telegram/functions/messages/hide-chat-join-request/), [`messages.importChatInvite()`](/reference/telegram/functions/messages/import-chat-invite/)

## Python error class

```python
from miniproto.errors import UserChannelsTooMuch
```

Public access: `miniproto.errors.UserChannelsTooMuch`.

[Schema sources](/reference/telegram/#provenance)
