---
title: "CHANNELS_TOO_MUCH"
description: "You have joined too many channels/supergroups."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHANNELS_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You have joined too many channels/supergroups.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.createChannel()`](/reference/telegram/functions/channels/create-channel/), [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`chatlists.joinChatlistInvite()`](/reference/telegram/functions/chatlists/join-chatlist-invite/), [`messages.hideAllChatJoinRequests()`](/reference/telegram/functions/messages/hide-all-chat-join-requests/), [`messages.hideChatJoinRequest()`](/reference/telegram/functions/messages/hide-chat-join-request/), [`messages.importChatInvite()`](/reference/telegram/functions/messages/import-chat-invite/), [`messages.migrateChat()`](/reference/telegram/functions/messages/migrate-chat/)

## Python error class

```python
from miniproto.errors import ChannelsTooMuch
```

Public access: `miniproto.errors.ChannelsTooMuch`.

[Schema sources](/reference/telegram/#provenance)
