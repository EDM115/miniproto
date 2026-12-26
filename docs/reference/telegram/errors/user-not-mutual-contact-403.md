---
title: "USER_NOT_MUTUAL_CONTACT"
description: "The provided user is not a mutual contact."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:USER_NOT_MUTUAL_CONTACT"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The provided user is not a mutual contact.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/)

## Python error class

```python
from miniproto.errors import UserNotMutualContact403
```

Public access: `miniproto.errors.UserNotMutualContact403`.

[Schema sources](/reference/telegram/#provenance)
