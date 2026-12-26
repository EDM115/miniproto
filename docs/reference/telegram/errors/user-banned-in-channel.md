---
title: "USER_BANNED_IN_CHANNEL"
description: "You're banned from sending messages in supergroups/channels."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:USER_BANNED_IN_CHANNEL"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You're banned from sending messages in supergroups/channels.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.getChannels()`](/reference/telegram/functions/channels/get-channels/), [`channels.getMessages()`](/reference/telegram/functions/channels/get-messages/), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`channels.leaveChannel()`](/reference/telegram/functions/channels/leave-channel/), [`messages.editMessage()`](/reference/telegram/functions/messages/edit-message/), [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.sendInlineBotResult()`](/reference/telegram/functions/messages/send-inline-bot-result/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`messages.sendMultiMedia()`](/reference/telegram/functions/messages/send-multi-media/), [`messages.sendReaction()`](/reference/telegram/functions/messages/send-reaction/), [`messages.setTyping()`](/reference/telegram/functions/messages/set-typing/), [`messages.updatePinnedMessage()`](/reference/telegram/functions/messages/update-pinned-message/), [`messages.uploadMedia()`](/reference/telegram/functions/messages/upload-media/), [`updates.getChannelDifference()`](/reference/telegram/functions/updates/get-channel-difference/), [`users.getUsers()`](/reference/telegram/functions/users/get-users/)

## Python error class

```python
from miniproto.errors import UserBannedInChannel
```

Public access: `miniproto.errors.UserBannedInChannel`.

[Schema sources](/reference/telegram/#provenance)
