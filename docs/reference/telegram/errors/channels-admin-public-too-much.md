---
title: "CHANNELS_ADMIN_PUBLIC_TOO_MUCH"
description: "You're admin of too many public channels, make some channels private to change the username of this channel."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:CHANNELS_ADMIN_PUBLIC_TOO_MUCH"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

You're admin of too many public channels, make some channels private to change the username of this channel.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.checkUsername()`](/reference/telegram/functions/channels/check-username/), `channels.editCreator` (unavailable in this API snapshot), [`channels.getAdminedPublicChannels()`](/reference/telegram/functions/channels/get-admined-public-channels/), [`channels.updateUsername()`](/reference/telegram/functions/channels/update-username/), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/)

## Python error class

```python
from miniproto.errors import ChannelsAdminPublicTooMuch
```

Public access: `miniproto.errors.ChannelsAdminPublicTooMuch`.

[Schema sources](/reference/telegram/#provenance)
