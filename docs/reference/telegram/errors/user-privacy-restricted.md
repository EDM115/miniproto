---
title: "USER_PRIVACY_RESTRICTED"
description: "The user's privacy settings do not allow you to do this."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "403:USER_PRIVACY_RESTRICTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The user's privacy settings do not allow you to do this.

## Error details

- code: 403
- parameterized: no
- mapped methods: [`channels.editAdmin()`](/reference/telegram/functions/channels/edit-admin/), `channels.editCreator` (unavailable in this API snapshot), [`channels.inviteToChannel()`](/reference/telegram/functions/channels/invite-to-channel/), [`help.getConfig()`](/reference/telegram/functions/help/get-config/), [`messages.addChatUser()`](/reference/telegram/functions/messages/add-chat-user/), [`messages.editChatCreator()`](/reference/telegram/functions/messages/edit-chat-creator/), [`messages.getOutboxReadDate()`](/reference/telegram/functions/messages/get-outbox-read-date/), [`phone.requestCall()`](/reference/telegram/functions/phone/request-call/)

## Python error class

```python
from miniproto.errors import UserPrivacyRestricted
```

Public access: `miniproto.errors.UserPrivacyRestricted`.

[Schema sources](/reference/telegram/#provenance)
