---
title: "CHANNEL_MONOFORUM_UNSUPPORTED"
description: "[Monoforums](https://core.telegram.org/api/channel#monoforums) do not support this feature."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHANNEL_MONOFORUM_UNSUPPORTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

[Monoforums](https://core.telegram.org/api/channel#monoforums) do not support this feature.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), `channels.editCreator` (unavailable in this API snapshot), `channels.getForumTopics` (unavailable in this API snapshot), [`channels.getParticipants()`](/reference/telegram/functions/channels/get-participants/), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`channels.updatePaidMessagesPrice()`](/reference/telegram/functions/channels/update-paid-messages-price/), [`messages.exportChatInvite()`](/reference/telegram/functions/messages/export-chat-invite/), [`messages.getPeerSettings()`](/reference/telegram/functions/messages/get-peer-settings/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.setTyping()`](/reference/telegram/functions/messages/set-typing/), [`stories.startLive()`](/reference/telegram/functions/stories/start-live/), [`users.getUsers()`](/reference/telegram/functions/users/get-users/)

## Python error class

```python
from miniproto.errors import ChannelMonoforumUnsupported
```

Public access: `miniproto.errors.ChannelMonoforumUnsupported`.

[Schema sources](/reference/telegram/#provenance)
